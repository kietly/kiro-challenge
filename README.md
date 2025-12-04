# Kiro Coding Challenge

This repository contains the solution for the Kiro coding challenge.

## Project Structure

This is a monorepo containing:

- **backend/** - FastAPI-based REST API backend
- **infrastructure/** - AWS CDK TypeScript infrastructure-as-code project

## Backend

FastAPI REST API with the following dependencies:
- FastAPI 0.115.5
- Pydantic 2.10.3
- boto3 1.35.76
- uvicorn 0.32.1

See [backend/README.md](backend/README.md) for setup instructions.

## Infrastructure

AWS CDK TypeScript project for infrastructure as code.

See [infrastructure/README.md](infrastructure/README.md) for deployment instructions.

## Completed Tasks

- ✅ Listed AWS resources (S3, EC2, Lambda, VPC)
- ✅ Updated S3 bucket tag from "incomplete" to "complete"
- ✅ Initialized monorepo with FastAPI backend and CDK infrastructure
# kiro-challenge
