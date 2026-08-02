import 'package:geolocator/geolocator.dart';

// Owner: Raghav. Wraps geolocator: permission handling + current position.
class LocationService {
  Future<bool> requestPermission() async {
    LocationPermission permission = await Geolocator.checkPermission();
    if (permission == LocationPermission.denied) {
      permission = await Geolocator.requestPermission();
    }
    return permission == LocationPermission.always ||
        permission == LocationPermission.whileInUse;
  }

  Future<Position?> getCurrentPosition() async {
    final hasPermission = await requestPermission();
    if (!hasPermission) return null;

    final serviceEnabled = await Geolocator.isLocationServiceEnabled();
    if (!serviceEnabled) return null;

    return Geolocator.getCurrentPosition(
      desiredAccuracy: LocationAccuracy.high,
    );
  }

  // TODO (Raghav, Day 2): periodic background ping -> POST /api/location/update.
  // TODO (Raghav, Day 4): safe fallback behavior when GPS is off / permission denied
  // / accuracy is poor — should degrade gracefully, not crash the send-money flow.
}
