import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

// Owner: Mannat. Day 1 deliverable.
// DPDP Act-style consent screen — explains location tracking purpose before
// requesting the OS-level permission (Raghav wires the actual permission request).
class OnboardingScreen extends StatefulWidget {
  const OnboardingScreen({super.key});

  @override
  State<OnboardingScreen> createState() => _OnboardingScreenState();
}

class _OnboardingScreenState extends State<OnboardingScreen> {
  bool _consentGiven = false;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Welcome')),
      body: Padding(
        padding: const EdgeInsets.all(24.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(Icons.location_on_outlined, size: 56, color: Theme.of(context).colorScheme.primary),
            const SizedBox(height: 20),
            Text('Why we need your location', style: Theme.of(context).textTheme.titleLarge),
            const SizedBox(height: 12),
            const Text(
              'SecureZone AI learns the places you usually transact from — like home or '
              'college — to tell the difference between a normal payment and one that '
              'looks out of place. Your location history is used only for this purpose '
              'and is never shared with third parties.',
              style: TextStyle(height: 1.5),
            ),
            const Spacer(),
            CheckboxListTile(
              value: _consentGiven,
              onChanged: (v) => setState(() => _consentGiven = v ?? false),
              title: const Text('I understand and consent to location tracking for fraud prevention'),
              controlAffinity: ListTileControlAffinity.leading,
              contentPadding: EdgeInsets.zero,
            ),
            const SizedBox(height: 12),
            SizedBox(
              width: double.infinity,
              child: FilledButton(
                onPressed: _consentGiven
                    ? () {
                        // TODO (Mannat): persist consent via shared_preferences.
                        // TODO (Raghav): trigger the actual OS location-permission request here.
                        context.go('/dashboard');
                      }
                    : null,
                child: const Padding(
                  padding: EdgeInsets.symmetric(vertical: 14),
                  child: Text('Continue'),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
