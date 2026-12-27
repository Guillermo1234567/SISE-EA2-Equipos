resource "aws_lambda_function" "prestamos" {
  function_name    = "ea2-prestamos-lambda"
  runtime          = "python3.12"
  handler          = "app.handler"
  filename         = "${path.module}/../dist/function.zip"
  source_code_hash = filebase64sha256("${path.module}/../dist/function.zip")
  role             = aws_iam_role.lambda_role.arn
  timeout          = 15
  memory_size      = 256

  environment {
    variables = {
      TABLE_NAME   = aws_dynamodb_table.prestamos.name
      DDB_ENDPOINT = "http://floci:4566"
    }
  }

  depends_on = [aws_iam_role_policy.lambda_permissions]
}