import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

// Owner: Mannat. Day 1-2 deliverable.
// Balance, quick send-money button, trusted zones map preview.
class DashboardScreen extends StatelessWidget {
  const DashboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('SecureZone AI')),
      body: RefreshIndicator(
        // TODO (Mannat): pull-to-refresh triggers balance + zones re-fetch via repository layer.
        onRefresh: () async {},
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            Card(
              child: Padding(
                padding: const EdgeInsets.all(20),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text('Available balance', style: Theme.of(context).textTheme.bodyMedium),
                    const SizedBox(height: 4),
                    // TODO (Mannat): wire to mock-banking balance from repository, not hardcoded.
                    Text('₹ 24,500.00', style: Theme.of(context).textTheme.headlineMedium),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 16),
            SizedBox(
              width: double.infinity,
              child: FilledButton.icon(
                onPressed: () => context.push('/send-money'),
                icon: const Icon(Icons.send),
                label: const Padding(
                  padding: EdgeInsets.symmetric(vertical: 10),
                  child: Text('Send Money'),
                ),
              ),
            ),
            const SizedBox(height: 24),
            Text('Your trusted zones', style: Theme.of(context).textTheme.titleMedium),
            const SizedBox(height: 8),
            GestureDetector(
              onTap: () => context.push('/trusted-zones'),
              child: Container(
                height: 140,
                decoration: BoxDecoration(
                  color: Theme.of(context).colorScheme.surfaceContainerHighest,
                  borderRadius: BorderRadius.circular(12),
                ),
                child: const Center(
                  // TODO (Raghav): replace with a real small Google Maps preview widget.
                  child: Text('Map preview — tap to open full trusted-zones map'),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
