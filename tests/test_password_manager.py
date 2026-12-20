
import unittest
from src.password_generator import generate_password


class TestPasswordGenerator(unittest.TestCase):

    def test_default_password_length(self):
        password = generate_password()
        self.assertEqual(len(password), 16)

    def test_custom_password_length(self):
        password = generate_password(20)
        self.assertEqual(len(password), 20)

    def test_short_password_length(self):
        with self.assertRaises(ValueError):
            generate_password(5)


if __name__ == "__main__":
    unittest.main()
