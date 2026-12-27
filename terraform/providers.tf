terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region     = "us-east-1"
  access_key = "test"
  secret_key = "test"

  skip_credentials_validation = true
  skip_metadata_api_check     = true

  endpoints {
    dynamodb   = "http://floci:4566"
    lambda     = "http://floci:4566"
    apigateway = "http://floci:4566"
    iam        = "http://floci:4566"
    sts        = "http://floci:4566"
  }
}