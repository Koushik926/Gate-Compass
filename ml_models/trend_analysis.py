"""
Topic Trend Analysis and Prediction Model

This module analyzes historical GATE question paper data to identify trends
and predict important topics for upcoming exams.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score
import joblib
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


class TopicTrendAnalyzer:
    """Analyze and predict topic trends for GATE CSE"""
    
    def __init__(self, data_path: str = "../data/processed/topic_summary.csv"):
        self.data_path = Path(data_path)
        self.model = None
        self.scaler = StandardScaler()
        self.feature_columns = []
        
    def load_data(self) -> pd.DataFrame:
        """Load processed topic summary data"""
        if not self.data_path.exists():
            raise FileNotFoundError(f"Data file not found: {self.data_path}")
        
        df = pd.read_csv(self.data_path)
        return df
    
    def engineer_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create features for trend prediction"""
        # Sort by topic and year
        df = df.sort_values(['subject', 'topic', 'year'])
        
        # Calculate rolling averages (3-year window)
        df['rolling_avg_weightage'] = df.groupby(['subject', 'topic'])['weightage_percentage'].transform(
            lambda x: x.rolling(window=3, min_periods=1).mean()
        )
        
        # Calculate year-over-year change
        df['weightage_change'] = df.groupby(['subject', 'topic'])['weightage_percentage'].diff()
        
        # Calculate trend direction (1: increasing, -1: decreasing, 0: stable)
        df['trend_direction'] = df['weightage_change'].apply(
            lambda x: 1 if x > 2 else (-1 if x < -2 else 0)
        )
        
        # Count appearances in recent years
        df['recent_appearances'] = df.groupby(['subject', 'topic'])['year'].transform(
            lambda x: x.rolling(window=3, min_periods=1).count()
        )
        
        # Calculate variance (topic consistency)
        df['weightage_variance'] = df.groupby(['subject', 'topic'])['weightage_percentage'].transform('var')
        
        # Years since last appearance with high weightage (>5%)
        df['years_since_high_weightage'] = 0
        for (subject, topic), group in df.groupby(['subject', 'topic']):
            high_weightage_years = group[group['weightage_percentage'] > 5]['year'].values
            if len(high_weightage_years) > 0:
                last_high_year = high_weightage_years[-1]
                df.loc[group.index, 'years_since_high_weightage'] = df.loc[group.index, 'year'] - last_high_year
        
        # Historical average
        df['historical_avg'] = df.groupby(['subject', 'topic'])['weightage_percentage'].transform('mean')
        
        # Encode categorical variables
        df['subject_encoded'] = pd.Categorical(df['subject']).codes
        df['topic_encoded'] = pd.Categorical(df['topic']).codes
        
        return df
    
    def prepare_training_data(self, df: pd.DataFrame, target_column: str = 'weightage_percentage') -> Tuple:
        """Prepare data for model training"""
        # Features for prediction
        self.feature_columns = [
            'year',
            'subject_encoded',
            'rolling_avg_weightage',
            'weightage_change',
            'trend_direction',
            'recent_appearances',
            'weightage_variance',
            'years_since_high_weightage',
            'historical_avg',
            'question_count',
            'total_marks'
        ]
        
        # Remove rows with NaN values
        df_clean = df.dropna(subset=self.feature_columns + [target_column])
        
        X = df_clean[self.feature_columns]
        y = df_clean[target_column]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        return X_train_scaled, X_test_scaled, y_train, y_test, df_clean
    
    def train_model(self, X_train, y_train) -> Dict:
        """Train the prediction model"""
        # Use Gradient Boosting Regressor
        self.model = GradientBoostingRegressor(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=5,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42
        )
        
        # Train the model
        self.model.fit(X_train, y_train)
        
        # Cross-validation score
        cv_scores = cross_val_score(
            self.model, X_train, y_train, 
            cv=5, scoring='r2'
        )
        
        metrics = {
            'cv_mean_r2': cv_scores.mean(),
            'cv_std_r2': cv_scores.std(),
            'feature_importance': dict(zip(
                self.feature_columns,
                self.model.feature_importances_
            ))
        }
        
        return metrics
    
    def evaluate_model(self, X_test, y_test) -> Dict:
        """Evaluate model performance"""
        from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
        
        y_pred = self.model.predict(X_test)
        
        metrics = {
            'mae': mean_absolute_error(y_test, y_pred),
            'rmse': np.sqrt(mean_squared_error(y_test, y_pred)),
            'r2': r2_score(y_test, y_pred)
        }
        
        return metrics
    
    def predict_next_year(self, df: pd.DataFrame, target_year: int = 2025) -> pd.DataFrame:
        """Predict topic weightages for the next year"""
        # Get latest data for each topic
        latest_data = df.sort_values('year').groupby(['subject', 'topic']).tail(1).copy()
        
        # Update year for prediction
        latest_data['year'] = target_year
        
        # Prepare features
        X_pred = latest_data[self.feature_columns]
        X_pred_scaled = self.scaler.transform(X_pred)
        
        # Make predictions
        predictions = self.model.predict(X_pred_scaled)
        
        # Add predictions to dataframe
        latest_data['predicted_weightage'] = predictions
        latest_data['predicted_weightage'] = latest_data['predicted_weightage'].clip(lower=0)  # No negative weightage
        
        # Calculate confidence score based on historical variance
        latest_data['confidence_score'] = 1 / (1 + latest_data['weightage_variance'].fillna(1))
        
        # Determine trend
        latest_data['predicted_trend'] = latest_data['trend_direction'].apply(
            lambda x: 'increasing' if x > 0 else ('decreasing' if x < 0 else 'stable')
        )
        
        # Sort by predicted weightage
        result = latest_data[['subject', 'topic', 'predicted_weightage', 'confidence_score', 
                              'historical_avg', 'predicted_trend']].sort_values(
            'predicted_weightage', ascending=False
        )
        
        return result
    
    def visualize_trends(self, df: pd.DataFrame, subject: str = None, top_n: int = 10):
        """Visualize topic trends"""
        if subject:
            df_viz = df[df['subject'] == subject]
            title_suffix = f" - {subject}"
        else:
            df_viz = df
            title_suffix = ""
        
        # Get top topics by average weightage
        top_topics = df_viz.groupby('topic')['weightage_percentage'].mean().nlargest(top_n).index
        df_top = df_viz[df_viz['topic'].isin(top_topics)]
        
        # Create visualization
        plt.figure(figsize=(14, 8))
        
        for topic in top_topics:
            topic_data = df_top[df_top['topic'] == topic]
            plt.plot(topic_data['year'], topic_data['weightage_percentage'], 
                    marker='o', label=topic, linewidth=2)
        
        plt.xlabel('Year', fontsize=12)
        plt.ylabel('Weightage Percentage', fontsize=12)
        plt.title(f'Topic Weightage Trends Over Years{title_suffix}', fontsize=14)
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        # Save plot
        output_dir = Path("../ml_models/visualizations")
        output_dir.mkdir(parents=True, exist_ok=True)
        
        filename = f"trends{'_' + subject if subject else ''}.png"
        plt.savefig(output_dir / filename, dpi=300, bbox_inches='tight')
        print(f"Saved visualization to {output_dir / filename}")
        
        plt.close()
    
    def save_model(self, path: str = "../ml_models/saved_models/trend_predictor.pkl"):
        """Save the trained model"""
        output_path = Path(path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'feature_columns': self.feature_columns
        }
        
        joblib.dump(model_data, output_path)
        print(f"Model saved to {output_path}")
    
    def load_model(self, path: str = "../ml_models/saved_models/trend_predictor.pkl"):
        """Load a trained model"""
        model_data = joblib.load(path)
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.feature_columns = model_data['feature_columns']
        print(f"Model loaded from {path}")


def main():
    """Main execution function"""
    print("=== GATE Topic Trend Analyzer ===\n")
    
    # Initialize analyzer
    analyzer = TopicTrendAnalyzer()
    
    try:
        # Load data
        print("Loading data...")
        df = analyzer.load_data()
        print(f"Loaded {len(df)} records")
        
        # Engineer features
        print("\nEngineering features...")
        df = analyzer.engineer_features(df)
        
        # Prepare training data
        print("\nPreparing training data...")
        X_train, X_test, y_train, y_test, df_clean = analyzer.prepare_training_data(df)
        print(f"Training samples: {len(X_train)}, Test samples: {len(X_test)}")
        
        # Train model
        print("\nTraining model...")
        train_metrics = analyzer.train_model(X_train, y_train)
        print(f"Cross-validation R² score: {train_metrics['cv_mean_r2']:.4f} ± {train_metrics['cv_std_r2']:.4f}")
        
        # Evaluate model
        print("\nEvaluating model...")
        test_metrics = analyzer.evaluate_model(X_test, y_test)
        print(f"Test MAE: {test_metrics['mae']:.4f}")
        print(f"Test RMSE: {test_metrics['rmse']:.4f}")
        print(f"Test R²: {test_metrics['r2']:.4f}")
        
        # Feature importance
        print("\nTop 5 Important Features:")
        feature_imp = sorted(train_metrics['feature_importance'].items(), 
                           key=lambda x: x[1], reverse=True)[:5]
        for feat, imp in feature_imp:
            print(f"  {feat}: {imp:.4f}")
        
        # Make predictions for next year
        print("\nPredicting for 2025...")
        predictions = analyzer.predict_next_year(df_clean, target_year=2025)
        
        # Save predictions
        output_dir = Path("../data/processed")
        predictions.to_csv(output_dir / "predictions_2025.csv", index=False)
        print(f"\nTop 10 Predicted Topics for 2025:")
        print(predictions.head(10).to_string(index=False))
        
        # Visualize trends
        print("\nGenerating visualizations...")
        analyzer.visualize_trends(df_clean, top_n=10)
        
        # Save model
        print("\nSaving model...")
        analyzer.save_model()
        
        print("\n✓ Analysis completed successfully!")
        
    except FileNotFoundError as e:
        print(f"\nError: {e}")
        print("Please run the question parser first to generate the required data.")
    except Exception as e:
        print(f"\nError occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
