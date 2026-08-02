import '../config/constants.dart';
import '../models/transaction_model.dart';
import '../services/api_client.dart';

// Owner: Mannat. Repository pattern — screens call this, never Dio directly.
// Day 3 deliverable: replaces mock decision logic in send_money_screen.dart.
class TransactionRepository {
  final _dio = ApiClient.instance.dio;

  Future<TransactionInitiateResponse> initiate(TransactionInitiateRequest request) async {
    final response = await _dio.post(
      ApiConstants.transactionInitiate,
      data: request.toJson(),
    );
    return TransactionInitiateResponse.fromJson(response.data as Map<String, dynamic>);
    // TODO (Mannat): wrap in try/catch for DioException -> map to a typed
    // NetworkError / TimeoutError so send_money_screen.dart can show a
    // meaningful error state instead of an unhandled exception.
  }

  Future<Map<String, dynamic>> getStatus(int transactionId) async {
    final response = await _dio.get('${ApiConstants.transactionStatus}/$transactionId/status');
    return response.data as Map<String, dynamic>;
    // Used for polling fallback while a guardian request is pending (Day 4).
  }
}
