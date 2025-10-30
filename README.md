# DevOps Employee Feedback - Local Demo

## Overview
This package provides a local-only DevOps demo to satisfy IA3 rubrics without using Azure (no cost).
It includes Terraform files that simulate infrastructure by creating a local folder, a Flask web app,
and a Jenkinsfile that demonstrates a full pipeline (Checkout → Build → Terraform simulate → Deploy → Verify).

## Quickstart (macOS, VS Code)
1. Ensure you have installed: Homebrew, Terraform, Python3, Git, and Jenkins (if you will use Jenkins).
2. Open this folder in VS Code.
3. To run the demo quickly (no Jenkins required), execute:
   ```bash
   sh demo.sh
   ```
   This runs Terraform to create `local_infra/`, installs Python deps, and starts the Flask app, then opens your browser.

4. If you want to run the Jenkins pipeline:
   - Start Jenkins: `brew services start jenkins-lts`
   - Open http://localhost:8080 and configure (install suggested plugins)
   - Create a Pipeline job that points to this repository and uses `Jenkinsfile` in the root.
   - Click "Build Now" to run the pipeline. After the 'Deploy' stage, app will be running at http://localhost:5000

## Files
- `terraform/` - terraform files that write a local file to `../local_infra/`
- `webapp/` - Flask app
- `Jenkinsfile` - pipeline to run locally (uses terraform to simulate infra)
- `demo.sh` - convenience script to run everything locally and open browser

## Notes for Report
- Take screenshots of:
  1. Terraform apply (terminal output)
  2. Jenkins build success (console output)
  3. Web app running in browser
- In the report, explain that Terraform is simulating infrastructure locally to avoid cloud costs, and that the Jenkins pipeline demonstrates CI/CD stages just like a cloud deployment.
