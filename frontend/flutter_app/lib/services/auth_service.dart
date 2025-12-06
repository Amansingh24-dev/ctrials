// lib/services/auth_service.dart
import 'package:dio/dio.dart';
import 'package:flutter/foundation.dart';

class AuthService {
  static const String baseUrl = 'http://localhost:8000/api';
  final Dio _dio = Dio();

  AuthService() {
    _dio.options.baseUrl = baseUrl;
    _dio.options.connectTimeout = const Duration(seconds: 30);
    _dio.options.receiveTimeout = const Duration(seconds: 30);
  }

  Future<Map<String, dynamic>> register({
    required String email,
    required String password,
    required String name,
    String? hospitalName,
  }) async {
    try {
      Response response = await _dio.post('/auth/register', data: {
        'email': email,
        'password': password,
        'name': name,
        'hospital_name': hospitalName,
      });
      return response.data;
    } on DioException catch (e) {
      if (kDebugMode) {
        print('Dio error: ${e.message}');
      }
      rethrow;
    }
  }

  Future<Map<String, dynamic>> login({
    required String email,
    required String password,
  }) async {
    try {
      Response response = await _dio.post('/auth/login', data: {
        'username': email,
        'password': password,
      });
      return response.data;
    } on DioException catch (e) {
      if (kDebugMode) {
        print('Dio error: ${e.message}');
      }
      rethrow;
    }
  }

  Future<Map<String, dynamic>> getCurrentUser(String token) async {
    try {
      _dio.options.headers['Authorization'] = 'Bearer $token';
      Response response = await _dio.get('/auth/me');
      return response.data;
    } on DioException catch (e) {
      if (kDebugMode) {
        print('Dio error: ${e.message}');
      }
      rethrow;
    }
  }
}
