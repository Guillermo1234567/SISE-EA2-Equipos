output "tabla_prestamos" {
  value = aws_dynamodb_table.prestamos.name
}

output "lambda_nombre" {
  value = aws_lambda_function.prestamos.function_name
}

output "api_id" {
  value = aws_api_gateway_rest_api.prestamos.id
}

output "url_host" {
  value = "http://localhost:14566/restapis/${aws_api_gateway_rest_api.prestamos.id}/dev/_user_request_"
}

output "url_container" {
  value = "http://floci:4566/restapis/${aws_api_gateway_rest_api.prestamos.id}/dev/_user_request_"
}