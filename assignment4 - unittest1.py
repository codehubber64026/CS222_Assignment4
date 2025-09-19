import unittest
import requests
import json

class TestWeatherAPI(unittest.TestCase):
    def test_first_json_parsing(self):
        url = "https://api.weather.gov/points/40.1934,-85.3864"
        try:
            response = requests.get(url)
            response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
            data = json.loads(response.text)
            
            # Assert that 'properties' and 'forecast' keys exist
            self.assertIn('properties', data)
            self.assertIn('forecast', data['properties'])
            
            # Assert that the 'forecast' value is a string (URL)
            self.assertIsInstance(data['properties']['forecast'], str)
            
        except requests.exceptions.RequestException as e:
            self.fail(f"Failed to download or parse first JSON: {e}")
        except json.JSONDecodeError as e:
            self.fail(f"Failed to decode first JSON: {e}")

# To run this test:
if __name__ == '__main__':
    unittest.main()
