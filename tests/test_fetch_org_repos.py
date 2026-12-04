import unittest
from unittest.mock import patch

import requests

from scripts.fetch_org_repos import fetch_open_pr_count


class FetchOpenPrCountTests(unittest.TestCase):
    @patch("scripts.fetch_org_repos.time.sleep")
    @patch("scripts.fetch_org_repos.github_headers", return_value={})
    @patch("scripts.fetch_org_repos.requests.get")
    def test_retries_server_error_then_returns_count(
        self, get, _github_headers, sleep
    ):
        server_error = requests.Response()
        server_error.status_code = 500

        success = requests.Response()
        success.status_code = 200
        success._content = b"[]"
        get.side_effect = [server_error, success]

        self.assertEqual(fetch_open_pr_count("org", "repo"), 0)
        self.assertEqual(get.call_count, 2)
        sleep.assert_called_once_with(1)

    @patch("scripts.fetch_org_repos.time.sleep")
    @patch("scripts.fetch_org_repos.github_headers", return_value={})
    @patch("scripts.fetch_org_repos.requests.get")
    def test_raises_after_retrying_server_errors(
        self, get, _github_headers, sleep
    ):
        server_error = requests.Response()
        server_error.status_code = 500
        get.return_value = server_error

        with self.assertRaises(requests.HTTPError):
            fetch_open_pr_count("org", "repo")

        self.assertEqual(get.call_count, 3)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2])


if __name__ == "__main__":
    unittest.main()
