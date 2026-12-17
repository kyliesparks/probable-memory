# Probable Memory: a Git and GitHub walkthrough

Practice a real development loop: **branch → write a test → make a change → commit → push → open a pull request → review → merge → sync**.

The demo is a tiny command-line tool that searches built-in notes about development workflows. You'll improve it so that `BRANCH` finds the same note as `branch`. The starter deliberately uses case-sensitive search so you can see your new test fail before you fix it.

## 1. Run the starter

You'll need Git, Python 3.12 or newer, and access to a GitHub repository where you can push branches and run Actions. Run these commands from the repository root. There are no Python dependencies to install.

```sh
python3 notes.py branch
python3 notes.py BRANCH
python3 -m unittest -v
```

The first command prints `Create a branch for each change.` The second prints `No matching notes.` The starter test should pass.

If you're starting from an empty repository with these starter files but no commits, **the repository owner** needs to publish the baseline once. With `main` checked out and `origin` pointing at the intended GitHub repository:

```sh
git status --short --branch
git remote -v
git add README.md notes.py test_notes.py .gitignore .github/workflows/tests.yml
git diff --cached
git commit -m "Add GitHub workflow demo starter"
git push -u origin main
```

If the starter is already on GitHub, skip the initial commit and push.

## 2. Branch off `main` and write a failing test

```sh
git switch main
git pull --ff-only origin main
git switch -c demo/case-insensitive-search
```

Add this method inside `FindNotesTests` in `test_notes.py`:

```python
    def test_search_ignores_case(self):
        self.assertEqual(
            find_notes("BRANCH"),
            ["Create a branch for each change."],
        )
```

Run `python3 -m unittest -v`. The new test should fail because `find_notes("BRANCH")` returns `[]`. If it doesn't, check that the method is indented inside the test class and that you're on the starter baseline.

## 3. Implement, verify, and commit

In `notes.py`, make `find_notes` compare the case-folded query with each case-folded note. Use Python's `str.casefold()` on both sides, but return the original note text. Update the command's help text so it no longer says the search is case-sensitive.

```sh
python3 -m unittest -v
python3 notes.py BRANCH
git diff
git add notes.py test_notes.py
git diff --cached
git commit -m "Make note search case-insensitive"
git push -u origin demo/case-insensitive-search
```

Both tests should now pass, and the command should print `Create a branch for each change.` The first diff shows unstaged changes; the cached diff shows exactly what will go into the commit.

## 4. Open and review a pull request

1. On GitHub, choose **Compare & pull request** for the branch you pushed. If that prompt isn't shown, go to **Pull requests → New pull request**. Set **base** to `main` and **compare** to `demo/case-insensitive-search`.
2. In the description, explain the behavior change and list the commands you ran to verify it.
3. Open **Files changed** and check that the diff contains the code and its test. Ask a collaborator to review it if one is available; if you're practicing solo, inspect the diff yourself.
4. Wait for the **Tests** workflow to pass. It runs the same unit-test command on pull requests targeting `main` and on pushes to `main`. If it fails, open the job log, fix the issue on your branch, commit the fix, and run `git push` to update the same pull request.
5. Once the review and checks are complete, merge through GitHub if you have permission. Otherwise, ask a maintainer to merge it.

## 5. Sync and verify the merged result

```sh
git switch main
git pull --ff-only origin main
git log --oneline -5
python3 notes.py BRANCH
python3 -m unittest -v
```

If uppercase search works from your local `main` and both tests pass, you've taken a change from a failing local test through a merged pull request.
