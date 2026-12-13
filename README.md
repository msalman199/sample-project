# 🚀 Lab 6: Configuring Multi-Runner Setup | Drone CI

<p align="center">
  <img src="https://img.shields.io/badge/Drone_CI-Multi--Runner-blue?style=for-the-badge&logo=drone" />
  <img src="https://img.shields.io/badge/Docker-Containerization-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Gitea-Git_Repository-609926?style=for-the-badge&logo=gitea&logoColor=white" />
  <img src="https://img.shields.io/badge/CI%2FCD-Automation-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Linux-Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" />
</p>

## 📌 Overview

This lab focuses on deploying and managing a multi-runner Continuous Integration (CI) environment using **Drone CI, Docker, Docker Compose, and Gitea**.

The objective is to configure a centralized Drone CI server connected to three independently configured runners, execute parallel pipeline jobs, monitor runner activity, and analyze workload distribution across the runner fleet.

This practical implementation demonstrates how distributed CI/CD infrastructure manages concurrent workloads, improves pipeline execution efficiency, and provides visibility into runner utilization.

## 🎯 Lab Objectives

By completing this lab, you will learn how to:

- 🚀 Deploy multiple Drone CI runners connected to one centralized server.
- ⚙️ Configure runner-specific names, capacities, and informational labels.
- 🔗 Integrate Drone CI with Gitea using OAuth2 authentication.
- 📦 Build and execute multi-stage CI/CD pipelines.
- 🔍 Verify pipeline execution through Docker container logs.
- 📊 Monitor CPU, memory, and runner availability.
- 📈 Analyze workload distribution across multiple runners.
- 🛠️ Troubleshoot RPC authentication, networking, and capacity-related issues.

## 🧰 Technologies & Tools

| Technology | Purpose |
|---|---|
| Drone CI | Continuous Integration and pipeline automation |
| Docker | Container management |
| Docker Compose | Multi-container orchestration |
| Gitea | Git repository management |
| Linux / Ubuntu | Lab operating system |
| Python | Sample application and unit testing |
| Bash Scripting | Monitoring and distribution analysis |
| Git | Version control |
| YAML | Pipeline and service configuration |

## 🏗️ Architecture

The lab implements a centralized Drone CI server connected to three independent Docker runners.

```text
                 Developer
                     |
                     |
                Git Push
                     |
                     ▼
              +-------------+
              |    Gitea    |
              | Git Server  |
              +-------------+
                     |
                     |
                     ▼
              +-------------+
              | Drone Server|
              |   Port 8080 |
              +-------------+
                     |
          RPC Communication
                     |
        +------------+------------+
        |            |            |
        ▼            ▼            ▼
  +-----------+ +-----------+ +-----------+
  | Runner 1  | | Runner 2  | | Runner 3  |
  | General   | | Build     | | Testing   |
  | Capacity 1| | Capacity 2| | Capacity 1|
  +-----------+ +-----------+ +-----------+
        |            |            |
        +------------+------------+
                     |
                     ▼
              Pipeline Execution
                     |
                     ▼
             Monitoring & Analysis
```

### ⚡ Runner Configuration

| Runner | Runner Name | Capacity | Informational Labels |
|---|---|---:|---|
| Runner 1 | runner-general-1 | 1 | general, development |
| Runner 2 | runner-build-2 | 2 | build, development, docker |
| Runner 3 | runner-test-3 | 1 | test, development, selenium |

**Total Runner Capacity: 4 Concurrent Steps**

> **Important:** In Drone CI Community Edition, custom `DRONE_RUNNER_LABELS` values are informational and do not provide arbitrary label-based step selection. Runner assignment is handled by the scheduler according to available capacity and supported platform requirements.

## 📚 Lab Tasks

### 🔹 Task 1: Deploy Drone Server and Three Runners

The first task establishes the complete multi-runner infrastructure.

**Activities:**

- Created the project directory structure.
- Configured Drone CI server using Docker Compose.
- Deployed Gitea as the Git repository backend.
- Configured Drone and Gitea OAuth2 integration.
- Created three independent Drone runner configurations.
- Assigned unique runner names and capacities.
- Configured informational runner labels.
- Connected all runners to the shared Docker network.
- Verified runner connectivity through Docker logs.

**Important Configuration Variables:**

```yaml
DRONE_RPC_PROTO=http
DRONE_RPC_HOST=drone-server:80
DRONE_RPC_SECRET=your-shared-rpc-secret

DRONE_RUNNER_CAPACITY=1
DRONE_RUNNER_NAME=runner-general-1
DRONE_RUNNER_LABELS=type:general,environment:development
```

**Verification Commands:**

```bash
docker ps

docker logs drone-runner-1 --tail 20

docker logs drone-runner-2 --tail 20

docker logs drone-runner-3 --tail 20

docker network ls
```

**Expected Result:**

All three runner containers successfully connect to the Drone server and become available for pipeline execution.

### 🔹 Task 2: Create a Pipeline and Verify Runner Execution

The second task focuses on building a sample Python application and executing a multi-stage CI/CD pipeline.

**Activities:**

- Created a Python sample application.
- Developed unit tests using Pytest.
- Created the `.drone.yml` pipeline configuration.
- Configured multiple pipeline stages.
- Implemented step dependencies using `depends_on`.
- Configured Linux AMD64 platform requirements.
- Pushed the repository to Gitea.
- Activated the repository in Drone CI.
- Triggered pipeline execution.
- Inspected runner logs to identify actual job execution.

**Pipeline Stages:**

| Pipeline Step | Description |
|---|---|
| checkout-validation | Validates repository files |
| unit-tests | Executes Python unit tests |
| build-application | Simulates application building |
| integration-tests | Executes application integration checks |
| security-scan | Simulates security scanning |

**Pipeline Configuration Example:**

```yaml
kind: pipeline
type: docker
name: multi-runner-pipeline

platform:
  os: linux
  arch: amd64

steps:
  - name: checkout-validation
    image: alpine:latest
    commands:
      - echo "Validating repository"

  - name: unit-tests
    image: python:3.9-slim
    commands:
      - pip install -r requirements.txt
      - python -m pytest test_app.py -v
    depends_on:
      - checkout-validation

  - name: build-application
    image: alpine:latest
    commands:
      - echo "Building application"
      - sleep 5
    depends_on:
      - checkout-validation

  - name: integration-tests
    image: python:3.9-slim
    commands:
      - python app.py
    depends_on:
      - build-application
      - unit-tests

  - name: security-scan
    image: alpine:latest
    commands:
      - echo "Running security checks"
    depends_on:
      - build-application
```

**Runner Verification:**

```bash
for i in 1 2 3; do
    echo "Checking Runner $i"

    docker logs drone-runner-$i 2>&1 \
    | grep -E "(stage|step|pipeline)" \
    | tail -20
done
```

**Expected Result:**

All five pipeline stages complete successfully, and runner logs provide evidence of which runner processed each step.

### 🔹 Task 3: Monitor and Analyze Runner Load Distribution

The third task introduces monitoring and analysis automation to evaluate the performance and utilization of the runner fleet.

#### 📊 Step 3.1: Runner Monitoring Script

Created a reusable Bash monitoring script to collect:

- Docker container status.
- Runner availability.
- CPU utilization.
- Memory consumption.
- Recent runner logs.
- Connection and execution activity.

**Monitoring Script:**

```bash
#!/bin/bash

echo "=== Drone Multi-Runner Monitoring ==="

echo "Timestamp: $(date)"

echo ""
echo "=== Container Status ==="

docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" \
| grep -E "(drone|gitea)"

echo ""
echo "=== Runner Resource Usage ==="

for runner in drone-runner-1 drone-runner-2 drone-runner-3
do
    if docker ps --format '{{.Names}}' | grep -q "^${runner}$"
    then
        echo "--- $runner ---"

        docker stats "$runner" --no-stream \
        --format "CPU: {{.CPUPerc}} Memory: {{.MemUsage}}"
    else
        echo "$runner is not running"
    fi
done

echo ""
echo "=== Recent Runner Logs ==="

for i in 1 2 3
do
    echo "--- Runner $i ---"

    docker logs --tail 10 drone-runner-$i 2>/dev/null
done
```

**Execute Monitoring Script:**

```bash
chmod +x monitor-runners.sh

./monitor-runners.sh
```

#### 📈 Step 3.2: Load Testing and Distribution Analysis

Created a load-testing pipeline containing six steps, including five independent jobs and one summary step.

The five independent jobs generate concurrent workloads to test the available runner capacity.

**Load Testing Pipeline:**

```yaml
kind: pipeline
type: docker
name: load-test-pipeline

platform:
  os: linux
  arch: amd64

steps:
  - name: load-test-1
    image: alpine:latest
    commands:
      - echo "Load Test Job 1"
      - sleep 10

  - name: load-test-2
    image: alpine:latest
    commands:
      - echo "Load Test Job 2"
      - sleep 10

  - name: load-test-3
    image: alpine:latest
    commands:
      - echo "Load Test Job 3"
      - sleep 10

  - name: load-test-4
    image: alpine:latest
    commands:
      - echo "Load Test Job 4"
      - sleep 10

  - name: load-test-5
    image: alpine:latest
    commands:
      - echo "Load Test Job 5"
      - sleep 10

  - name: load-test-summary
    image: alpine:latest
    commands:
      - echo "All parallel jobs completed"
    depends_on:
      - load-test-1
      - load-test-2
      - load-test-3
      - load-test-4
      - load-test-5
```

**Monitor Pipeline Execution:**

```bash
watch -n 3 ./monitor-runners.sh
```

#### 📉 Step 3.3: Distribution Analysis Script

Developed an automated Bash script to analyze runner logs and identify the distribution of pipeline step references.

**Analysis Script:**

```bash
#!/bin/bash

echo "=== Multi-Runner Load Distribution Analysis ==="

STEP_NAMES="load-test-1 load-test-2 load-test-3 load-test-4 load-test-5 load-test-summary"

declare -A RUNNER_HITS

RUNNER_HITS[1]=0
RUNNER_HITS[2]=0
RUNNER_HITS[3]=0

echo ""
echo "=== Runner Configuration ==="

for i in 1 2 3
do
    name=$(docker exec drone-runner-$i \
    printenv DRONE_RUNNER_NAME 2>/dev/null)

    capacity=$(docker exec drone-runner-$i \
    printenv DRONE_RUNNER_CAPACITY 2>/dev/null)

    echo "Runner $i: $name | Capacity: $capacity"
done

echo ""
echo "=== Step-to-Runner Mapping ==="

for step in $STEP_NAMES
do
    found_on=""

    for i in 1 2 3
    do
        if docker logs drone-runner-$i 2>&1 | grep -q "$step"
        then
            found_on="$found_on drone-runner-$i"

            RUNNER_HITS[$i]=$((RUNNER_HITS[$i] + 1))
        fi
    done

    if [ -z "$found_on" ]
    then
        echo "$step -> NOT FOUND"
    else
        echo "$step -> $found_on"
    fi
done

echo ""
echo "=== Distribution Summary ==="

total=0

for i in 1 2 3
do
    total=$((total + RUNNER_HITS[$i]))
done

for i in 1 2 3
do
    hits=${RUNNER_HITS[$i]}

    if [ "$total" -gt 0 ]
    then
        pct=$((hits * 100 / total))
    else
        pct=0
    fi

    echo "Runner $i handled $hits references (~${pct}%)"
done
```

**Execute Analysis:**

```bash
chmod +x analyze-distribution.sh

./analyze-distribution.sh
```

**Expected Result:**

The analysis generates:

- Runner configuration information.
- Step-to-runner mapping.
- Runner activity counts.
- Approximate distribution percentages.
- Visibility into workload concentration.

> Note: This script analyzes log references, not an authoritative execution ledger. Retried jobs or historical logs may produce duplicate matches. For accurate production reporting, correlate build IDs, stage IDs, and runner execution records.

## 🔍 Important Drone CI Concepts Learned

### 1. Runner Capacity

Runner capacity defines the maximum number of concurrent pipeline steps a runner can execute.

In this lab:

```text
Runner 1 = 1 concurrent step
Runner 2 = 2 concurrent steps
Runner 3 = 1 concurrent step

Total Capacity = 4 concurrent steps
```

### 2. RPC Authentication

Drone runners communicate with the Drone server using RPC authentication.

The `DRONE_RPC_SECRET` must match between the server and all runners.

### 3. Runner Labels

`DRONE_RUNNER_LABELS` provides informational metadata about runner capabilities. In the Community Edition configuration used here, these labels do not automatically route arbitrary pipeline steps.

### 4. Pipeline Dependencies

The `depends_on` property controls execution order and establishes dependencies between pipeline steps.

### 5. Workload Distribution

The Drone scheduler distributes queued work according to runner availability and capacity.

Monitoring runner logs provides practical evidence of actual execution activity.

## 🛠️ Troubleshooting

| Problem | Possible Cause | Solution |
|---|---|---|
| RPC Unauthenticated | Mismatched RPC secrets | Verify `DRONE_RPC_SECRET` |
| Runner cannot connect | Incorrect network configuration | Inspect Docker networks |
| Pipeline remains queued | Runner capacity exhausted | Check available capacity |
| Gitea authentication fails | Incorrect OAuth credentials | Verify Client ID and Secret |
| Git Push returns 401 | Incorrect Git credentials | Verify Gitea username and password |
| Runner container stops | Container or configuration issue | Inspect Docker logs |
| Pipeline step not found in logs | Build incomplete or insufficient log history | Check build status and logs |

**Useful Troubleshooting Commands:**

```bash
docker ps -a

docker network ls

docker network inspect drone-multi-runner_drone-network

docker logs drone-server

docker logs drone-runner-1

docker logs drone-runner-2

docker logs drone-runner-3

docker-compose ps
```

## 🧹 Cleanup

After completing the lab, remove the containers and networks to release system resources.

```bash
cd ~/drone-multi-runner/runners

docker-compose -f runner1-docker-compose.yml down

docker-compose -f runner2-docker-compose.yml down

docker-compose -f runner3-docker-compose.yml down

cd ~/drone-multi-runner/server

docker-compose down

docker network rm drone-multi-runner_drone-network 2>/dev/null || true
```

## 🎓 Skills Gained

Through this hands-on lab, I developed practical experience in:

- 🚀 Drone CI server deployment and configuration.
- ⚙️ Multi-runner CI/CD infrastructure management.
- 🐳 Docker container orchestration.
- 🔗 Gitea integration and OAuth2 authentication.
- 📦 YAML-based CI/CD pipeline development.
- 🧪 Python application testing and validation.
- 📊 Runner resource monitoring.
- 📈 Automated workload distribution analysis.
- 🐧 Linux administration and Bash scripting.
- 🔍 CI/CD troubleshooting and performance analysis.

## 🏆 Conclusion

Successfully completed **Lab 6: Configuring Multi-Runner Setup**, implementing a distributed Drone CI environment consisting of one centralized Drone server, Gitea integration, and three independently configured runners.

Configured runner-specific names, capacities, and informational labels, established secure RPC communication, and developed a multi-stage CI/CD pipeline using supported Drone configuration syntax.

Additionally, implemented automated monitoring and distribution-analysis scripts to inspect runner resource utilization, verify pipeline execution through container logs, and evaluate workload distribution across the runner fleet.

This lab strengthened my practical understanding of distributed CI/CD architecture, container orchestration, runner capacity management, pipeline automation, and infrastructure troubleshooting.

🚀 **Continuous Learning | CI/CD Automation | DevOps Engineering | Infrastructure as Code**

---

<p align="center">
  <b>💡 Learn • Build • Automate • Deploy • Monitor</b>
  <br><br>
  <i>Building practical DevOps skills through hands-on cloud-native labs.</i>
</p>
