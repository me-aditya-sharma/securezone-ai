// Owner: Mannat / Siddid (keep API_BASE_URL in sync with backend/.env.example CORS settings).
// Decision string constants MUST match backend/app/services/risk_engine/decision.py exactly.

class ApiConstants {
  // Android emulator default — override via --dart-define=API_BASE_URL=... for real devices
  static const String baseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'http://10.0.2.2:8000',
  );

  static const String locationUpdate = '/api/location/update';
  static const String zones = '/api/zones';
  static const String transactionInitiate = '/api/transaction/initiate';
  static const String transactionStatus = '/api/transaction'; // + /{id}/status
  static const String guardianRespond = '/api/guardian/respond';
}

class DecisionValues {
  static const String allow = 'ALLOW';
  static const String reverify = 'REVERIFY';
  static const String guardianRequired = 'GUARDIAN_REQUIRED';
}
