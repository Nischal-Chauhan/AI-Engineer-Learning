
import unittest
from unittest.mock import patch, MagicMock

from ai_analyzer import analyze_resume


class TestAIAnalyzer(unittest.TestCase):

    def setUp(self):
        self.resume_text = """
        Rahul Sharma
        Skills: Python, SQL, Excel, Data Analysis
        Experience: 2 years
        """

        self.job_description = """
        Junior Data Analyst
        Required Skills: Python, SQL, Excel, Power BI
        """

        self.mock_analysis = {
            "match_score": 75,
            "matched_skills": ["Python", "SQL", "Excel"],
            "missing_skills": ["Power BI"],
            "strengths": ["Relevant technical skills"],
            "weaknesses": ["Power BI experience missing"],
            "recommendations": ["Learn Power BI"]
        }

    @patch("ai_analyzer.client.models.generate_content")
    def test_successful_analysis(self, mock_generate):

        mock_response = MagicMock()
        mock_response.text = str(self.mock_analysis).replace("'", '"')

        mock_generate.return_value = mock_response

        result = analyze_resume(
            self.resume_text,
            self.job_description
        )

        self.assertEqual(result["match_score"], 75)
        self.assertIn("Python", result["matched_skills"])
        self.assertIn("Power BI", result["missing_skills"])

        mock_generate.assert_called_once()

    @patch("ai_analyzer.client.models.generate_content")
    def test_invalid_json_response(self, mock_generate):

        mock_response = MagicMock()
        mock_response.text = "Invalid JSON response"

        mock_generate.return_value = mock_response

        with self.assertRaises(ValueError):
            analyze_resume(
                self.resume_text,
                self.job_description
            )


if __name__ == "__main__":
    unittest.main()
