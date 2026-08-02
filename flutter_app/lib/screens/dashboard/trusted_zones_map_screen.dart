import 'package:flutter/material.dart';

// Owner: Raghav (map/zone data) + Aditya (screen polish per Day 2 task list).
// Google Maps Flutter plugin renders dots/heatmap for the user's learned trust zones.
// TODO (Raghav): swap the placeholder body for GoogleMap widget once
// GOOGLE_MAPS_API_KEY is configured (see flutter_app/.env.example).
class TrustedZonesMapScreen extends StatelessWidget {
  const TrustedZonesMapScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Trusted Zones')),
      body: const Center(
        child: Padding(
          padding: EdgeInsets.all(24),
          child: Text(
            'GoogleMap widget goes here.\n\n'
            'Fetch zones from GET /api/zones/{user_id} via the repository layer, '
            'and render each as a circle overlay using radius_m and center_lat/center_lng.\n\n'
            'Cold-start note: if zones list is empty, show an empty-state message '
            'instead of a blank map (see implementation-plan review notes).',
            textAlign: TextAlign.center,
          ),
        ),
      ),
    );
  }
}
