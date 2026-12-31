import unittest

from build import build, state


def run(wf, conclusion, path=".github/workflows/t.yml"):
    return {"workflow_id": wf, "conclusion": conclusion, "path": path}


class StateTest(unittest.TestCase):
    def test_no_runs_is_unlit(self):
        self.assertEqual(state([]), "unlit")

    def test_only_the_newest_run_of_a_workflow_counts(self):
        self.assertEqual(state([run(1, "success"), run(1, "failure")]), "lit")

    def test_any_failing_workflow_smokes(self):
        self.assertEqual(state([run(1, "success"), run(2, "failure")]), "smoking")

    def test_cancelled_and_github_jobs_are_ignored(self):
        runs = [run(1, "cancelled"), run(2, "failure", "dynamic/pages/pages-build-deployment"), run(1, "success")]
        self.assertEqual(state(runs), "lit")


class BuildTest(unittest.TestCase):
    def test_skips_forks_and_archived_and_reads_each_repo(self):
        def repo(name, fork=False, archived=False):
            return {"name": name, "full_name": f"me/{name}", "html_url": f"https://github.com/me/{name}",
                    "default_branch": "main", "fork": fork, "archived": archived}

        def fetch(path):
            if path.startswith("/users/"):
                return [repo("a"), repo("b", fork=True), repo("c", archived=True)]
            return {"workflow_runs": [run(1, "success")]}

        self.assertEqual(build("me", fetch)["candles"],
                         [{"name": "a", "url": "https://github.com/me/a", "state": "lit"}])


if __name__ == "__main__":
    unittest.main()
