import 'package:dio/dio.dart';

import '../config/constants.dart';

// Owner: Mannat. Single Dio instance shared by all repositories.
// Includes basic retry-friendly timeouts; add interceptors for auth headers
// once JWT auth is introduced.
class ApiClient {
  ApiClient._internal() {
    _dio = Dio(BaseOptions(
      baseUrl: ApiConstants.baseUrl,
      connectTimeout: const Duration(seconds: 8),
      receiveTimeout: const Duration(seconds: 8),
      headers: {'Content-Type': 'application/json'},
    ));
  }

  static final ApiClient instance = ApiClient._internal();
  late final Dio _dio;

  Dio get dio => _dio;
}
