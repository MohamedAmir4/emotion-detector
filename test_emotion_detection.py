"""
Unit tests for the emotion_detector function.
Uses unittest.mock to simulate Watson NLP API responses.
"""
import unittest
from unittest.mock import patch, MagicMock
import json
from EmotionDetection import emotion_detector


def make_mock_response(anger, disgust, fear, joy, sadness):
    """Helper: create a mock requests.Response for Watson NLP."""
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.text = json.dumps({
        "emotionPredictions": [{
            "emotion": {
                "anger": anger,
                "disgust": disgust,
                "fear": fear,
                "joy": joy,
                "sadness": sadness
            }
        }]
    })
    return mock_resp


class TestEmotionDetector(unittest.TestCase):
    """Unit tests for emotion_detector function."""

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_joy_emotion(self, mock_post):
        """Test that joyful text returns joy as dominant emotion."""
        mock_post.return_value = make_mock_response(0.1, 0.05, 0.05, 0.85, 0.1)
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result['dominant_emotion'], 'joy')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_anger_emotion(self, mock_post):
        """Test that angry text returns anger as dominant emotion."""
        mock_post.return_value = make_mock_response(0.9, 0.1, 0.05, 0.02, 0.1)
        result = emotion_detector("I am really angry at this")
        self.assertEqual(result['dominant_emotion'], 'anger')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_disgust_emotion(self, mock_post):
        """Test that disgusting text returns disgust as dominant emotion."""
        mock_post.return_value = make_mock_response(0.1, 0.88, 0.05, 0.02, 0.1)
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result['dominant_emotion'], 'disgust')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_sadness_emotion(self, mock_post):
        """Test that sad text returns sadness as dominant emotion."""
        mock_post.return_value = make_mock_response(0.1, 0.05, 0.05, 0.05, 0.9)
        result = emotion_detector("I am really sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_fear_emotion(self, mock_post):
        """Test that fearful text returns fear as dominant emotion."""
        mock_post.return_value = make_mock_response(0.1, 0.05, 0.87, 0.02, 0.1)
        result = emotion_detector("I am terrified about losing my job")
        self.assertEqual(result['dominant_emotion'], 'fear')

    def test_blank_input_returns_none(self):
        """Test that blank input returns None values without calling API."""
        result = emotion_detector("")
        self.assertIsNone(result['dominant_emotion'])
        self.assertIsNone(result['anger'])

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_status_400_returns_none(self, mock_post):
        """Test that a 400 response returns None values."""
        mock_resp = MagicMock()
        mock_resp.status_code = 400
        mock_post.return_value = mock_resp
        result = emotion_detector("some text")
        self.assertIsNone(result['dominant_emotion'])


if __name__ == '__main__':
    unittest.main()
