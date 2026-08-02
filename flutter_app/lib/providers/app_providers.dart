import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../repositories/transaction_repository.dart';
import '../repositories/guardian_repository.dart';
import '../services/location_service.dart';
import '../services/fcm_service.dart';
import '../services/biometric_service.dart';

// Owner: shared — each member adds providers for the pieces they own.
// Keep repositories/services as providers (not singletons instantiated inline
// in widgets) so screens stay testable.

final transactionRepositoryProvider = Provider<TransactionRepository>((ref) {
  return TransactionRepository();
});

final guardianRepositoryProvider = Provider<GuardianRepository>((ref) {
  return GuardianRepository();
});

final locationServiceProvider = Provider<LocationService>((ref) {
  return LocationService();
});

final fcmServiceProvider = Provider<FcmService>((ref) {
  return FcmService();
});

final biometricServiceProvider = Provider<BiometricService>((ref) {
  return BiometricService();
});

// TODO (Mannat/Aditya): add StateNotifierProvider for the current transaction's
// pending decision, so send_money_screen and intervention_screen can share state
// without passing everything through router `extra`.
