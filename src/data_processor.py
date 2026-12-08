#!/usr/bin/env python3
"""
Data Processor - Validates and processes transit route data
"""

import pandas as pd
import json
import os
from pathlib import Path
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class RouteValidator:
    """Validates transit route data"""
    
    def __init__(self):
        self.errors = []
        self.warnings = []
    
    def validate_csv(self, filepath: str) -> Dict:
        """Validate CSV route data"""
        try:
            df = pd.read_csv(filepath)
            required_columns = ['route_num', 'route_name', 'direction', 'stop_name', 
                              'stop_lat', 'stop_lon', 'radius_m']
            
            # Check required columns
            missing = [col for col in required_columns if col not in df.columns]
            if missing:
                self.errors.append(f"Missing required columns: {missing}")
                return {"valid": False, "errors": self.errors}
            
            # Validate coordinates
            if not ((df['stop_lat'] >= -90) & (df['stop_lat'] <= 90)).all():
                self.errors.append("Latitude values must be between -90 and 90")
            
            if not ((df['stop_lon'] >= -180) & (df['stop_lon'] <= 180)).all():
                self.errors.append("Longitude values must be between -180 and 180")
            
            # Validate radii
            if (df['radius_m'] <= 0).any():
                self.errors.append("Radius must be positive")
            
            return {
                "valid": len(self.errors) == 0,
                "errors": self.errors,
                "warnings": self.warnings,
                "row_count": len(df)
            }
            
        except Exception as e:
            self.errors.append(f"Error reading CSV: {str(e)}")
            return {"valid": False, "errors": self.errors}

class DataProcessor:
    """Processes and transforms route data"""
    
    def __init__(self, input_path: str):
        self.input_path = input_path
        self.data = None
    
    def load_data(self) -> bool:
        """Load data from input file"""
        try:
            if self.input_path.endswith('.csv'):
                self.data = pd.read_csv(self.input_path)
                logger.info(f"Loaded {len(self.data)} rows from CSV")
                return True
            elif self.input_path.endswith('.json'):
                with open(self.input_path, 'r', encoding='utf-8') as f:
                    self.data = json.load(f)
                logger.info(f"Loaded JSON data with {len(self.data.get('routes', []))} routes")
                return True
            else:
                logger.error(f"Unsupported file format: {self.input_path}")
                return False
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            return False
    
    def process_routes(self) -> Dict:
        """Process routes and generate structured output"""
        if self.data is None:
            return {"error": "No data loaded"}
        
        try:
            # Group by route
            if isinstance(self.data, pd.DataFrame):
                routes = {}
                for route_num, group in self.data.groupby('route_num'):
                    routes[str(route_num)] = {
                        "route_num": route_num,
                        "route_name": group['route_name'].iloc[0],
                        "stops": group.to_dict('records')
                    }
                return {"routes": routes}
            else:
                # Already structured JSON
                return self.data
                
        except Exception as e:
            logger.error(f"Error processing routes: {e}")
            return {"error": str(e)}

def main():
    """Main function for command line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Process transit route data')
    parser.add_argument('--input', required=True, help='Input CSV or JSON file')
    parser.add_argument('--output', help='Output JSON file')
    parser.add_argument('--validate', action='store_true', help='Validate only')
    
    args = parser.parse_args()
    
    # Validate input file exists
    if not os.path.exists(args.input):
        print(f"Error: Input file not found: {args.input}")
        return
    
    processor = DataProcessor(args.input)
    
    if args.validate:
        validator = RouteValidator()
        if args.input.endswith('.csv'):
            result = validator.validate_csv(args.input)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return
    
    if processor.load_data():
        result = processor.process_routes()
        
        if args.output:
            try:
                with open(args.output, 'w', encoding='utf-8') as f:
                    json.dump(result, f, indent=2, ensure_ascii=False)
                print(f"Data written to {args.output}")
            except Exception as e:
                print(f"Error writing output: {e}")
        else:
            print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
