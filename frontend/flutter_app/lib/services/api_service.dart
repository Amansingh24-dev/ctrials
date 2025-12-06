// lib/services/api_service.dart
import 'package:dio/dio.dart';
import 'package:flutter/foundation.dart';

class ApiService {
  static const String baseUrl = 'http://localhost:8000/api';
  final Dio _dio = Dio();

  ApiService() {
    _dio.options.baseUrl = baseUrl;
    _dio.options.connectTimeout = const Duration(seconds: 30);
    _dio.options.receiveTimeout = const Duration(seconds: 30);
  }

  Future<Map<String, dynamic>> checkEligibility({
    required String patientPdfPath,
    required String trialPdfPath,
    required int userId,
  }) async {
    try {
      FormData formData = FormData.fromMap({
        'patient_pdf': await MultipartFile.fromFile(patientPdfPath),
        'trial_pdf': await MultipartFile.fromFile(trialPdfPath),
        'user_id': userId,
      });

      Response response = await _dio.post(
        '/eligibility/check',
        data: formData,
      );

      return response.data;
    } on DioException catch (e) {
      if (kDebugMode) {
        print('Dio error: ${e.message}');
      }
      rethrow;
    }
  }

  Future<List<dynamic>> getCheckHistory(int userId) async {
    try {
      Response response = await _dio.get('/eligibility/history/$userId');
      return response.data;
    } on DioException catch (e) {
      if (kDebugMode) {
        print('Dio error: ${e.message}');
      }
      rethrow;
    }
  }
}
