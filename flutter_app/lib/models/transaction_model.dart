// Owner: Mannat. Mirrors backend/app/schemas/transaction.py exactly.
// If you change a field name here, it MUST also change in the backend schema
// and docs/API_CONTRACT.md — all three must stay in sync.

class TransactionInitiateResponse {
  final int transactionId;
  final double locationScore;
  final double behaviorScore;
  final double combinedScore;
  final String decision; // ALLOW | REVERIFY | GUARDIAN_REQUIRED
  final List<String> reasons;
  final String status;

  TransactionInitiateResponse({
    required this.transactionId,
    required this.locationScore,
    required this.behaviorScore,
    required this.combinedScore,
    required this.decision,
    required this.reasons,
    required this.status,
  });

  factory TransactionInitiateResponse.fromJson(Map<String, dynamic> json) {
    return TransactionInitiateResponse(
      transactionId: json['transaction_id'] as int,
      locationScore: (json['location_score'] as num).toDouble(),
      behaviorScore: (json['behavior_score'] as num).toDouble(),
      combinedScore: (json['combined_score'] as num).toDouble(),
      decision: json['decision'] as String,
      reasons: List<String>.from(json['reasons'] as List),
      status: json['status'] as String,
    );
  }
}

class TransactionInitiateRequest {
  final int userId;
  final String recipient;
  final double amount;
  final double lat;
  final double lng;

  TransactionInitiateRequest({
    required this.userId,
    required this.recipient,
    required this.amount,
    required this.lat,
    required this.lng,
  });

  Map<String, dynamic> toJson() => {
        'user_id': userId,
        'recipient': recipient,
        'amount': amount,
        'lat': lat,
        'lng': lng,
      };
}
