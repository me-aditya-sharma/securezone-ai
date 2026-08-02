import 'package:local_auth/local_auth.dart';

// Owner: Aditya. Used by the Intervention screen's "Re-verify with fingerprint" button.
class BiometricService {
  final _auth = LocalAuthentication();

  Future<bool> canCheckBiometrics() async {
    final canCheck = await _auth.canCheckBiometrics;
    final isSupported = await _auth.isDeviceSupported();
    return canCheck && isSupported;
  }

  Future<bool> authenticate() async {
    try {
      return await _auth.authenticate(
        localizedReason: 'Verify it\'s you to continue this transaction',
        options: const AuthenticationOptions(biometricOnly: false, stickyAuth: true),
      );
    } catch (_) {
      return false;
    }
  }
}
