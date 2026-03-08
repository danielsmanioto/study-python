output "lambda_function_name" {
  description = "Name of the deployed Lambda function."
  value       = aws_lambda_function.login.function_name
}

output "lambda_function_arn" {
  description = "ARN of the deployed Lambda function."
  value       = aws_lambda_function.login.arn
}

output "lambda_iam_role_arn" {
  description = "ARN of the IAM execution role attached to the Lambda function."
  value       = aws_iam_role.lambda_exec.arn
}
