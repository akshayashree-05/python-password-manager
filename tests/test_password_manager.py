
import unittest


class TestPasswordManager(unittest.TestCase):

    def test_website_name(self):
        website = "github.com"
        self.assertEqual(website, "github.com")

    def test_empty_website(self):
        website = ""
        self.assertEqual(website, "")

    def test_password_data(self):
        record = {
            "username": "student",
            "password": "sample123"
        }

        self.assertIn("username", record)
        self.assertIn("password", record)


if __name__ == "__main__":
    unittest.main()
