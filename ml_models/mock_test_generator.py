"""
Mock Test Generator

Generates balanced GATE CSE mock tests based on predicted topic distributions
and historical difficulty patterns.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Optional
import json
from datetime import datetime
import random


class MockTestGenerator:
    """Generate GATE CSE mock tests based on predictions"""
    
    def __init__(
        self,
        questions_db: str = "../data/processed/processed_questions.csv",
        predictions: str = "../data/processed/predictions_2025.csv"
    ):
        """
        Initialize the mock test generator
        
        Args:
            questions_db: Path to processed questions database
            predictions: Path to topic predictions
        """
        self.questions_db_path = Path(questions_db)
        self.predictions_path = Path(predictions)
        
        # GATE CSE exam structure
        self.exam_structure = {
            "General Aptitude": {
                "marks": 15,
                "questions": 10,  # 5 x 1-mark, 5 x 2-mark
                "distribution": {"1_mark": 5, "2_mark": 5}
            },
            "Technical": {
                "marks": 85,
                "questions": 55,  # 25 x 1-mark, 30 x 2-mark
                "distribution": {"1_mark": 25, "2_mark": 30}
            }
        }
        
        self.total_marks = 100
        self.total_questions = 65
        self.duration_minutes = 180
    
    def load_data(self) -> tuple[pd.DataFrame, pd.DataFrame]:
        """Load questions and predictions"""
        questions = pd.read_csv(self.questions_db_path)
        predictions = pd.read_csv(self.predictions_path) if self.predictions_path.exists() else None
        
        return questions, predictions
    
    def calculate_topic_distribution(
        self,
        predictions: Optional[pd.DataFrame],
        total_technical_questions: int = 55
    ) -> Dict[str, int]:
        """
        Calculate number of questions per topic based on predictions
        
        Args:
            predictions: Predicted topic weightages
            total_technical_questions: Total technical questions to distribute
            
        Returns:
            Dictionary mapping topic to question count
        """
        if predictions is None or predictions.empty:
            # Fallback: equal distribution
            return {}
        
        # Calculate questions based on predicted weightage
        # Normalize weightages to sum to 100
        total_weightage = predictions['predicted_weightage'].sum()
        predictions['normalized_weightage'] = (
            predictions['predicted_weightage'] / total_weightage * 100
        )
        
        # Calculate question count (proportional to weightage)
        predictions['question_count'] = (
            predictions['normalized_weightage'] / 100 * total_technical_questions
        ).round().astype(int)
        
        # Adjust for rounding errors
        current_total = predictions['question_count'].sum()
        diff = total_technical_questions - current_total
        
        if diff != 0:
            # Adjust the topic with highest weightage
            max_idx = predictions['predicted_weightage'].idxmax()
            predictions.loc[max_idx, 'question_count'] += diff
        
        # Create distribution dictionary
        distribution = {}
        for _, row in predictions.iterrows():
            key = f"{row['subject']}_{row['topic']}"
            distribution[key] = int(row['question_count'])
        
        return distribution
    
    def select_questions(
        self,
        questions_df: pd.DataFrame,
        topic_distribution: Dict[str, int],
        difficulty_mix: Dict[str, float] = None
    ) -> List[Dict]:
        """
        Select questions based on distribution and difficulty
        
        Args:
            questions_df: DataFrame of all questions
            topic_distribution: Desired topic distribution
            difficulty_mix: Difficulty distribution (easy, medium, hard percentages)
            
        Returns:
            List of selected questions
        """
        if difficulty_mix is None:
            difficulty_mix = {
                'easy': 0.30,
                'medium': 0.50,
                'hard': 0.20
            }
        
        selected_questions = []
        
        # Select General Aptitude questions
        ga_questions = questions_df[questions_df['subject'] == 'GA']
        if len(ga_questions) >= self.exam_structure['General Aptitude']['questions']:
            ga_selected = ga_questions.sample(
                n=self.exam_structure['General Aptitude']['questions']
            )
            selected_questions.extend(ga_selected.to_dict('records'))
        
        # Select Technical questions based on distribution
        for topic_key, count in topic_distribution.items():
            if count == 0:
                continue
            
            # Parse topic key
            parts = topic_key.split('_', 1)
            if len(parts) != 2:
                continue
            
            subject, topic = parts
            
            # Filter questions for this topic
            topic_questions = questions_df[
                (questions_df['subject'] == subject) & 
                (questions_df['topic'] == topic)
            ]
            
            if len(topic_questions) == 0:
                continue
            
            # Calculate difficulty distribution for this topic
            easy_count = int(count * difficulty_mix['easy'])
            medium_count = int(count * difficulty_mix['medium'])
            hard_count = count - easy_count - medium_count
            
            # Select questions by difficulty
            selected = []
            
            for difficulty, needed_count in [
                ('easy', easy_count),
                ('medium', medium_count),
                ('hard', hard_count)
            ]:
                difficulty_questions = topic_questions[
                    topic_questions['difficulty'] == difficulty
                ]
                
                available = min(needed_count, len(difficulty_questions))
                if available > 0:
                    sampled = difficulty_questions.sample(n=available)
                    selected.extend(sampled.to_dict('records'))
            
            selected_questions.extend(selected)
        
        return selected_questions
    
    def create_mock_test(
        self,
        title: str,
        description: str = "",
        use_predictions: bool = True,
        difficulty_mix: Optional[Dict[str, float]] = None
    ) -> Dict:
        """
        Create a complete mock test
        
        Args:
            title: Test title
            description: Test description
            use_predictions: Use ML predictions for topic distribution
            difficulty_mix: Custom difficulty distribution
            
        Returns:
            Complete mock test as dictionary
        """
        # Load data
        questions_df, predictions_df = self.load_data()
        
        # Calculate topic distribution
        if use_predictions and predictions_df is not None:
            topic_distribution = self.calculate_topic_distribution(
                predictions_df,
                self.exam_structure['Technical']['questions']
            )
        else:
            topic_distribution = {}
        
        # Select questions
        selected_questions = self.select_questions(
            questions_df,
            topic_distribution,
            difficulty_mix
        )
        
        # Shuffle questions
        random.shuffle(selected_questions)
        
        # Assign question numbers
        for i, q in enumerate(selected_questions, 1):
            q['test_question_number'] = i
        
        # Create test metadata
        mock_test = {
            "metadata": {
                "title": title,
                "description": description,
                "total_marks": self.total_marks,
                "duration_minutes": self.duration_minutes,
                "total_questions": len(selected_questions),
                "created_at": datetime.now().isoformat(),
                "exam_structure": self.exam_structure,
                "topic_distribution": topic_distribution
            },
            "questions": selected_questions,
            "statistics": self._calculate_test_statistics(selected_questions)
        }
        
        return mock_test
    
    def _calculate_test_statistics(self, questions: List[Dict]) -> Dict:
        """Calculate statistics about the test"""
        if not questions:
            return {}
        
        df = pd.DataFrame(questions)
        
        stats = {
            "total_questions": len(questions),
            "total_marks": df['marks'].sum() if 'marks' in df.columns else 0,
            "subject_distribution": df['subject'].value_counts().to_dict() if 'subject' in df.columns else {},
            "difficulty_distribution": df['difficulty'].value_counts().to_dict() if 'difficulty' in df.columns else {},
            "avg_marks_per_question": df['marks'].mean() if 'marks' in df.columns else 0
        }
        
        return stats
    
    def save_mock_test(
        self,
        mock_test: Dict,
        output_dir: str = "../data/mock_tests",
        filename: Optional[str] = None
    ):
        """
        Save mock test to file
        
        Args:
            mock_test: Mock test dictionary
            output_dir: Output directory
            filename: Optional custom filename
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"mock_test_{timestamp}.json"
        
        filepath = output_path / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(mock_test, f, indent=2, ensure_ascii=False)
        
        print(f"Mock test saved to: {filepath}")
        return filepath
    
    def generate_answer_key(self, mock_test: Dict) -> pd.DataFrame:
        """Generate answer key for the mock test"""
        questions = mock_test['questions']
        
        answer_key = []
        for q in questions:
            answer_key.append({
                'question_number': q.get('test_question_number'),
                'subject': q.get('subject'),
                'topic': q.get('topic'),
                'correct_answer': q.get('correct_answer'),
                'marks': q.get('marks'),
                'difficulty': q.get('difficulty')
            })
        
        return pd.DataFrame(answer_key)
    
    def export_for_students(
        self,
        mock_test: Dict,
        output_dir: str = "../data/mock_tests",
        include_answers: bool = False
    ):
        """
        Export test in student-friendly format
        
        Args:
            mock_test: Mock test dictionary
            output_dir: Output directory
            include_answers: Whether to include answers
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create question paper (without answers)
        question_paper = {
            "title": mock_test['metadata']['title'],
            "instructions": [
                f"Total Marks: {mock_test['metadata']['total_marks']}",
                f"Duration: {mock_test['metadata']['duration_minutes']} minutes",
                f"Total Questions: {mock_test['metadata']['total_questions']}",
                "Negative Marking: 1/3 marks for each wrong answer",
                "All questions are compulsory"
            ],
            "questions": []
        }
        
        for q in mock_test['questions']:
            student_q = {
                "question_number": q['test_question_number'],
                "marks": q['marks'],
                "question_text": q['question_text'],
                "options": q.get('options', {})
            }
            
            if include_answers:
                student_q['correct_answer'] = q['correct_answer']
                student_q['explanation'] = q.get('explanation')
            
            question_paper['questions'].append(student_q)
        
        # Save question paper
        qp_filename = f"question_paper_{timestamp}.json"
        with open(output_path / qp_filename, 'w', encoding='utf-8') as f:
            json.dump(question_paper, f, indent=2, ensure_ascii=False)
        
        print(f"Question paper saved to: {output_path / qp_filename}")
        
        # Save answer key separately
        if include_answers:
            answer_key = self.generate_answer_key(mock_test)
            ak_filename = f"answer_key_{timestamp}.csv"
            answer_key.to_csv(output_path / ak_filename, index=False)
            print(f"Answer key saved to: {output_path / ak_filename}")


def main():
    """Main function to generate mock tests"""
    print("=== GATE Mock Test Generator ===\n")
    
    generator = MockTestGenerator()
    
    try:
        # Generate a mock test
        print("Generating mock test...")
        
        mock_test = generator.create_mock_test(
            title="GATE CSE 2025 - Mock Test 1",
            description="Full-length mock test based on predicted topic trends for GATE CSE 2025",
            use_predictions=True,
            difficulty_mix={'easy': 0.30, 'medium': 0.50, 'hard': 0.20}
        )
        
        # Print statistics
        print("\n=== Test Statistics ===")
        print(f"Total Questions: {mock_test['statistics']['total_questions']}")
        print(f"Total Marks: {mock_test['statistics']['total_marks']}")
        print(f"\nSubject Distribution:")
        for subject, count in mock_test['statistics']['subject_distribution'].items():
            print(f"  {subject}: {count} questions")
        print(f"\nDifficulty Distribution:")
        for diff, count in mock_test['statistics']['difficulty_distribution'].items():
            print(f"  {diff.capitalize()}: {count} questions")
        
        # Save mock test
        generator.save_mock_test(mock_test)
        
        # Export for students
        generator.export_for_students(mock_test, include_answers=True)
        
        print("\n✓ Mock test generated successfully!")
        
    except FileNotFoundError as e:
        print(f"\nError: {e}")
        print("Please ensure the required data files exist.")
    except Exception as e:
        print(f"\nError occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
