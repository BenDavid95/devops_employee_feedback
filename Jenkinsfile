pipeline {
    agent any

    environment {
        LOCAL_INfra = "${WORKSPACE}/local_infra"
    }

    stages {
        stage('Checkout') {
            steps {
                echo "Checking out source code..."
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo "Installing Python deps..."
                sh 'python3 -m pip install -r webapp/requirements.txt'
            }
        }

        stage('Terraform (simulate)') {
            steps {
                echo "Running terraform in terraform/ (this will create a local_infra folder)"
                sh 'cd terraform && terraform init -input=false && terraform apply -auto-approve -input=false'
            }
        }

        stage('Deploy (local)') {
            steps {
                echo "Copying webapp files to local_infra and starting the app"
                sh '''
                mkdir -p ${LOCAL_INfra}
                rsync -av --delete webapp/ ${LOCAL_INfra}/webapp/
                pkill -f "python3 ${LOCAL_INfra}/webapp/app.py" || true
                nohup python3 ${LOCAL_INfra}/webapp/app.py > ${LOCAL_INfra}/app.log 2>&1 &
                sleep 2
                '''
            }
        }

        stage('Verify') {
            steps {
                echo "Listing local_infra contents:"
                sh 'ls -R ${LOCAL_INfra} || true'
                sh 'echo "App should be available at http://localhost:5000"'
            }
        }
    }
}
