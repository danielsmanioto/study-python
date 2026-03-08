variable "aws_region" {
  description = "AWS region where the Lambda function will be deployed."
  type        = string
  default     = "us-east-1"
}

variable "function_name" {
  description = "Name of the Lambda function."
  type        = string
  default     = "lambda-login"
}

variable "lambda_runtime" {
  description = "Python runtime for the Lambda function (e.g. python3.12, python3.11)."
  type        = string
  default     = "python3.12"
}

variable "log_retention_days" {
  description = "CloudWatch log retention in days."
  type        = number
  default     = 14
}

variable "log_level" {
  description = "Log level passed to the Lambda function via environment variable."
  type        = string
  default     = "INFO"
}

variable "tags" {
  description = "Tags applied to all resources."
  type        = map(string)
  default = {
    Project   = "study-python"
    ManagedBy = "terraform"
  }
}
