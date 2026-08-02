import '../config/constants.dart';
import '../services/api_client.dart';

// Owner: Aditya. Day 4 deliverable. Backs the guardian approval screen.
class GuardianRepository {
  final _dio = ApiClient.instance.dio;

  Future<Map<String, dynamic>> respond({
    required int guardianRequestId,
    required String action, // "approve" | "deny"
  }) async {
    final response = await _dio.post(
      ApiConstants.guardianRespond,
      data: {
        'guardian_request_id': guardianRequestId,
        'action': action,
      },
    );
    return response.data as Map<String, dynamic>;
  }
}
