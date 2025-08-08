# Text Analyzer API

A simple Python web application that exposes a RESTful API endpoint for basic text analysis. The project is containerized with Docker and deployed to AWS ECS Fargate using Infrastructure as Code (Terraform). CI/CD automation is handled via GitHub Actions.

---

## Architecture Overview

This solution uses the following AWS services:

- **Amazon ECS (Fargate):** Serverless container hosting for the Flask app.
- **Amazon ECR:** Container image registry.
- **IAM:** Secure roles for ECS tasks and services.
- **CloudWatch Logs:** Centralized logging for container output.

**Architecture Diagram:**

```
+---------------------+
|   User / Client     |
+----------+----------+
           |
           v
+---------------------+
|   Application Load  |
|      Balancer       |
+----------+----------+
           |
           v
+---------------------+
|   ECS Fargate Task  |
| (Flask API running) |
+----------+----------+
           |
           v
+---------------------+
|      CloudWatch     |
|        Logs         |
+---------------------+
```

---

## Design Decisions

- **AWS ECS Fargate:** Chosen for its serverless container orchestration, removing the need to manage servers.
- **Security:** ECS tasks run with a dedicated IAM role with least privilege. Network access is restricted via security groups and VPC settings to prevent public exposure.
- **CI/CD:** GitHub Actions automates linting, building, pushing images to ECR, and deploying to ECS using Terraform.
- **Containerization:** The app uses a lightweight Python image and runs as a non-root user for security.

---

## API Usage

### Endpoint

`POST /analyze`

**Request Body:**
```json
{
  "text": "I love cloud engineering!"
}
```

**Response:**
```json
{
  "original_text": "I love cloud engineering!",
  "word_count": 4,
  "character_count": 23
}
```

---

## Setup and Deployment Instructions

### Prerequisites

- AWS account with permissions for ECS, ECR, IAM, CloudWatch, and VPC.
- AWS CLI configured locally.
- Terraform installed.
- Docker installed.
- GitHub account for CI/CD.

### 1. Clone the Repository

```sh
git clone https://github.com/NjukiG/text-analyzer.git
cd text-analyzer
```

### 2. Build and Test Locally

```sh
docker build -t text-analyzer .
docker run -p 5000:5000 text-analyzer
```

Test the API locally:
```sh
curl -X POST http://localhost:5000/analyze -H "Content-Type: application/json" -d '{"text": "Hello world"}'
```

### 3. Provision AWS Infrastructure

1. **Set AWS Credentials**  
   Export your AWS credentials as environment variables (do not commit secrets):

   ```sh
   export AWS_ACCESS_KEY_ID=your-access-key
   export AWS_SECRET_ACCESS_KEY=your-secret-key
   export AWS_DEFAULT_REGION=eu-west-1
   ```

2. **Initialize and Apply Terraform**

   ```sh
   terraform init
   terraform apply
   ```

   This will:
   - Create an ECR repository.
   - Provision ECS cluster, task definition, service, IAM roles, and networking.

### 4. Push Docker Image to ECR

```sh
aws ecr get-login-password --region eu-west-1 | docker login --username AWS --password-stdin <your-account-id>.dkr.ecr.eu-west-1.amazonaws.com
docker tag text-analyzer:latest <your-account-id>.dkr.ecr.eu-west-1.amazonaws.com/text-analyzer-repo:latest
docker push <your-account-id>.dkr.ecr.eu-west-1.amazonaws.com/text-analyzer-repo:latest
```

### 5. Deploy to ECS Fargate

Terraform will automatically deploy the latest image to ECS. If you update the image, re-run `terraform apply` to update the service.

### 6. CI/CD Pipeline

- On push to `main`, GitHub Actions will:
  - Lint/test code.
  - Build and push Docker image to ECR.
  - Apply Terraform to update ECS service.

**Note:** Store AWS credentials in GitHub Secrets for CI/CD.

---

## Security

- The ECS service is not publicly accessible; access is restricted via security groups and VPC configuration.
- IAM roles are scoped to least privilege.
- No secrets are committed to the repository.

---

## Troubleshooting

- Check ECS task logs in CloudWatch for errors.
- Ensure your AWS credentials and permissions are correct.
- Verify networking settings if the service is unreachable.

---

## License

MIT License

---

## Author
George Njuki