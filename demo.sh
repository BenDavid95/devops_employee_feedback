#!/usr/bin/env bash
set -e

echo "=== Local DevOps Demo Script ==="
echo "1) Running Terraform to create local infra..."
cd terraform
terraform init -input=false
terraform apply -auto-approve -input=false
cd ..

echo "2) Installing python dependencies..."
python3 -m pip install -r webapp/requirements.txt

echo "3) Copying webapp to local_infra and starting app in background..."
mkdir -p local_infra/webapp
rsync -av --delete webapp/ local_infra/webapp/
# Kill any previous instance
pkill -f "python3 local_infra/webapp/app.py" || true
nohup python3 local_infra/webapp/app.py > local_infra/app.log 2>&1 &

sleep 1
echo "App started. Opening browser at http://localhost:5000"
# macOS open command
open "http://localhost:5000" || true

echo "Demo complete. Check local_infra/ for simulated infra files and logs at local_infra/app.log"
