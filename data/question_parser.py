"""
Data Processing Pipeline for GATE Question Papers

This script processes raw GATE CSE question papers and structures them
into a database format for analysis and prediction.
"""

import json
import pandas as pd
from pathlib import Path
from typing import List, Dict, Optional
import re
from datetime import datetime


class GATEQuestionParser:
    """Parse and structure GATE question papers"""
    
    def __init__(self, data_dir: str = "../data"):
        self.data_dir = Path(data_dir)
        self.raw_dir = self.data_dir / "raw" / "question_papers"
        self.processed_dir = self.data_dir / "processed"
        
        # Create directories if they don't exist
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        
        # GATE CSE subject mapping
        self.subjects = {
            "DSA": "Data Structures and Algorithms",
            "DBMS": "Database Management Systems",
            "OS": "Operating Systems",
            "CN": "Computer Networks",
            "CO": "Computer Organization and Architecture",
            "TOC": "Theory of Computation",
            "CD": "Compiler Design",
            "DM": "Discrete Mathematics",
            "DLD": "Digital Logic and Design",
            "PL": "Programming and Languages",
            "GA": "General Aptitude"
        }
    
    def parse_json_questions(self, file_path: Path) -> List[Dict]:
        """
        Parse questions from JSON format
        
        Expected JSON structure:
        {
            "year": 2024,
            "questions": [
                {
                    "question_number": "1",
                    "subject": "DSA",
                    "topic": "Arrays",
                    "question_text": "...",
                    "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
                    "correct_answer": "B",
                    "marks": 1,
                    "difficulty": "medium"
                }
            ]
        }
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        questions = []
        year = data.get('year')
        
        for q in data.get('questions', []):
            question = {
                'year': year,
                'question_number': q.get('question_number'),
                'subject': q.get('subject'),
                'topic': q.get('topic'),
                'subtopic': q.get('subtopic'),
                'question_text': q.get('question_text'),
                'options': q.get('options'),
                'correct_answer': q.get('correct_answer'),
                'explanation': q.get('explanation'),
                'marks': float(q.get('marks', 1.0)),
                'negative_marks': float(q.get('negative_marks', 0.33)),
                'difficulty': q.get('difficulty', 'medium').lower(),
                'question_type': q.get('question_type', 'MCQ'),
                'reference': q.get('reference')
            }
            questions.append(question)
        
        return questions
    
    def process_all_years(self, start_year: int = 2010, end_year: int = 2024) -> pd.DataFrame:
        """Process question papers for all years"""
        all_questions = []
        
        for year in range(start_year, end_year + 1):
            file_path = self.raw_dir / f"gate_{year}.json"
            
            if file_path.exists():
                print(f"Processing {year}...")
                questions = self.parse_json_questions(file_path)
                all_questions.extend(questions)
            else:
                print(f"Warning: {file_path} not found. Skipping {year}.")
        
        df = pd.DataFrame(all_questions)
        return df
    
    def calculate_statistics(self, df: pd.DataFrame) -> Dict:
        """Calculate statistics from the question dataset"""
        stats = {
            'total_questions': len(df),
            'years_covered': sorted(df['year'].unique().tolist()),
            'subject_distribution': df['subject'].value_counts().to_dict(),
            'difficulty_distribution': df['difficulty'].value_counts().to_dict(),
            'avg_marks_per_question': df['marks'].mean(),
            'total_marks_per_year': df.groupby('year')['marks'].sum().to_dict()
        }
        
        return stats
    
    def save_processed_data(self, df: pd.DataFrame, filename: str = "processed_questions.csv"):
        """Save processed questions to CSV"""
        output_path = self.processed_dir / filename
        df.to_csv(output_path, index=False)
        print(f"Saved processed data to {output_path}")
        
        # Also save as JSON for easy inspection
        json_path = self.processed_dir / filename.replace('.csv', '.json')
        df.to_json(json_path, orient='records', indent=2)
        print(f"Saved JSON format to {json_path}")
    
    def generate_topic_summary(self, df: pd.DataFrame) -> pd.DataFrame:
        """Generate topic-wise summary across years"""
        summary = df.groupby(['year', 'subject', 'topic']).agg({
            'question_number': 'count',
            'marks': 'sum',
            'difficulty': lambda x: x.mode()[0] if len(x) > 0 else 'medium'
        }).reset_index()
        
        summary.columns = ['year', 'subject', 'topic', 'question_count', 'total_marks', 'common_difficulty']
        
        # Calculate weightage percentage per year
        year_totals = df.groupby('year')['marks'].sum().to_dict()
        summary['weightage_percentage'] = summary.apply(
            lambda row: (row['total_marks'] / year_totals[row['year']]) * 100,
            axis=1
        )
        
        return summary


def create_sample_data():
    """Create sample data files for demonstration"""
    sample_data_2024 = {
        "year": 2024,
        "questions": [
            {
                "question_number": "1",
                "subject": "DSA",
                "topic": "Arrays",
                "subtopic": "Array Operations",
                "question_text": "What is the time complexity of accessing an element in an array?",
                "options": {
                    "A": "O(1)",
                    "B": "O(n)",
                    "C": "O(log n)",
                    "D": "O(n²)"
                },
                "correct_answer": "A",
                "explanation": "Array access is direct using index, hence O(1)",
                "marks": 1,
                "negative_marks": 0.33,
                "difficulty": "easy",
                "question_type": "MCQ",
                "reference": "Cormen - Introduction to Algorithms, Chapter 2"
            },
            {
                "question_number": "2",
                "subject": "OS",
                "topic": "Process Scheduling",
                "subtopic": "CPU Scheduling Algorithms",
                "question_text": "Which scheduling algorithm may cause starvation?",
                "options": {
                    "A": "FCFS",
                    "B": "Round Robin",
                    "C": "Priority Scheduling",
                    "D": "SJF"
                },
                "correct_answer": "C",
                "explanation": "Priority scheduling can cause starvation of low-priority processes",
                "marks": 2,
                "negative_marks": 0.66,
                "difficulty": "medium",
                "question_type": "MCQ",
                "reference": "Galvin - Operating System Concepts, Chapter 5"
            }
        ]
    }
    
    # Create sample file
    Path("../data/raw/question_papers").mkdir(parents=True, exist_ok=True)
    sample_file = Path("../data/raw/question_papers/gate_2024_sample.json")
    
    with open(sample_file, 'w', encoding='utf-8') as f:
        json.dump(sample_data_2024, f, indent=2)
    
    print(f"Created sample data at {sample_file}")


if __name__ == "__main__":
    # Create sample data for demonstration
    create_sample_data()
    
    # Initialize parser
    parser = GATEQuestionParser()
    
    # Process all available question papers
    print("Processing GATE question papers...")
    df = parser.process_all_years(2010, 2024)
    
    if not df.empty:
        # Calculate statistics
        stats = parser.calculate_statistics(df)
        print("\n=== Statistics ===")
        print(f"Total questions: {stats['total_questions']}")
        print(f"Years covered: {stats['years_covered']}")
        print(f"Subject distribution: {stats['subject_distribution']}")
        
        # Save processed data
        parser.save_processed_data(df)
        
        # Generate topic summary
        topic_summary = parser.generate_topic_summary(df)
        parser.save_processed_data(topic_summary, "topic_summary.csv")
        
        print("\nData processing completed successfully!")
    else:
        print("\nNo data found. Please add question papers in JSON format to data/raw/question_papers/")
