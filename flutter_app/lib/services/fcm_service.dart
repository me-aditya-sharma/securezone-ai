import 'package:firebase_messaging/firebase_messaging.dart';

// Owner: Aditya. Day 4 deliverable.
// Handles FCM token registration and foreground/background message handling
// for the guardian-approval push flow.
class FcmService {
  final _messaging = FirebaseMessaging.instance;

  Future<String?> initAndGetToken() async {
    await _messaging.requestPermission();
    return _messaging.getToken();
    // TODO (Aditya): send this token to the backend so it's stored on the
    // guardians.fcm_token column (needs a small "register guardian device"
    // endpoint — not in the original 5-endpoint list, add if needed).
  }

  void listenForegroundMessages(void Function(RemoteMessage message) onMessage) {
    FirebaseMessaging.onMessage.listen(onMessage);
    // TODO (Aditya): also register a background handler via
    // FirebaseMessaging.onBackgroundMessage(_backgroundHandler) in main.dart,
    // and implement the polling/manual-refresh fallback mentioned in the plan
    // for when push delivery is delayed.
  }
}
