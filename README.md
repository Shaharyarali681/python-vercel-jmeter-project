# Python Vercel + GitHub Actions + JMeter project

## What this project demonstrates
- A small Python FastAPI task manager.
- Push to GitHub `main` triggers the workflow in `.github/workflows/deploy-and-load-test.yml`.
- GitHub Actions builds and deploys the Python app to Vercel.
- The same workflow runs Apache JMeter against the new deployment and uploads its results as a GitHub Actions artifact.

**Important:** `tests/load-test.jmx` is the actual JMeter test plan. The YAML workflow installs JMeter and executes that `.jmx` plan. JMeter is not a Vercel runtime dependency; it runs on the GitHub Actions runner after deployment.

## 1. Create the Vercel project
1. Sign in to Vercel and create/import a project.
2. Link this repository to that Vercel project, or use the Vercel CLI once from this folder with `vercel link`.
3. In Vercel, ensure the project is linked to the GitHub repository and Python/FastAPI is detected.

## 2. Add GitHub repository secrets
In GitHub: Repository -> Settings -> Secrets and variables -> Actions -> New repository secret.
Add these three values from your Vercel account/project:
- `VERCEL_TOKEN`
- `VERCEL_ORG_ID`
- `VERCEL_PROJECT_ID`

You can find the IDs in the Vercel project/team settings or in `.vercel/project.json` after running `vercel link`. Never commit tokens or `.vercel` credentials.

## 3. Push the project
```bash
git init
git add .
git commit -m "Initial Python Vercel and JMeter project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the GitHub URL with your own repository URL.

## 4. Demonstrate the assignment to your instructor
1. Open the live Vercel URL and show the Task Manager.
2. Change a visible string in `app.py` (for example, change the page heading `DevOps Task Manager`).
3. Commit and push:
```bash
git add .
git commit -m "Update project heading"
git push
```
4. Open GitHub -> Actions and show `Deploy Python app and run JMeter`.
5. When the workflow succeeds, refresh the Vercel live URL. The updated heading should appear.
6. Open the workflow run's Artifacts section and download `jmeter-load-test-results` to show the JMeter output.

## 5. Run locally (optional)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/WSL: source .venv/bin/activate
pip install -r requirements.txt
pip install uvicorn
uvicorn app:app --reload
```
Open `http://127.0.0.1:8000`.

## 6. JMeter test plan
The test uses a small demonstration load: 5 virtual users, 5-second ramp-up, 3 loops, and requests to `/`, `/health`, and `/api/tasks`.
It is intentionally light. Only run load tests against systems you own or have permission to test. Do not increase users or loops on a public production site without approval.

## Viva points
- **Git:** version control; records project history.
- **GitHub:** hosts the Git repository and runs Actions workflows.
- **YAML:** configuration format used by GitHub Actions to define triggers, jobs, and steps.
- **CI/CD:** automation from code change to build, deployment, and verification.
- **Vercel:** hosting/deployment platform for the Python web app.
- **FastAPI:** Python web framework used for the API and homepage.
- **Apache JMeter:** load-testing tool that sends concurrent requests and records response results.
- **JMX:** XML-based JMeter test-plan file; it defines thread groups, samplers, and assertions.
- **Virtual users / threads:** simulated concurrent users.
- **Ramp-up:** time JMeter takes to start all configured threads.
- **Loop count:** number of times each thread repeats the test.
- **Assertion:** check that a response meets an expected condition, here HTTP 200.
- **Artifact:** file saved by a GitHub Actions run, such as JMeter's `.jtl` results.

## Note about automatic deployments
Vercel's built-in Git integration can also deploy on each push. This project uses the YAML workflow so your instructor can see the deployment and JMeter steps in the GitHub Actions run. Avoid enabling a second competing deployment workflow unless you intentionally want both.
