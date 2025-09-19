import unittest
import requests
import json

class TestWeatherAPISecondPhase(unittest.TestCase):
    def setUp(self):
        # Obtain the forecast URL from the first API call
        first_url = "https://api.weather.gov/points/40.1934,-85.3864"
        try:
            response = requests.get(first_url)
            response.raise_for_status()
            data = json.loads(response.text)
            self.forecast_url = data['properties']['forecast']
        except (requests.exceptions.RequestException, json.JSONDecodeError, KeyError) as e:
            self.fail(f"Setup failed: Could not retrieve forecast URL from first API call: {e}")

    def test_second_json_parsing_and_data_extraction(self):
        try:
            response = requests.get(self.forecast_url)
            response.raise_for_status()
            forecast_data = json.loads(response.text)
            
            # Assert that 'properties' and 'periods' keys exist
            self.assertIn('properties', forecast_data)
            self.assertIn('periods', forecast_data['properties'])
            
            periods = forecast_data['properties']['periods']
            self.assertEqual(len(periods), 14) # Assert there are 14 objects
            
            for period in periods:
                # Assert required keys exist and have correct types
                self.assertIn('name', period)
                self.assertIsInstance(period['name'], str)
                
                self.assertIn('temperature', period)
                self.assertIsInstance(period['temperature'], (int, float)) # Temperature can be int or float
                
                self.assertIn('detailedForecast', period)
                self.assertIsInstance(period['detailedForecast'], str)
                
        except requests.exceptions.RequestException as e:
            self.fail(f"Failed to download or parse second JSON: {e}")
        except json.JSONDecodeError as e:
            self.fail(f"Failed to decode second JSON: {e}")
        except AssertionError as e:
            self.fail(f"Data extraction or validation failed: {e}")

# To run this test:
if __name__ == '__main__':
    unittest.main()