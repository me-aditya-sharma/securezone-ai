import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../config/constants.dart';

// Owner: Aditya. This is the hero screen from the implementation plan.
// Shown when combinedScore triggers REVERIFY or GUARDIAN_REQUIRED.
// Day 1: mock UI. Day 3: connected to real decision from /api/transaction/initiate.
// Day 4: "Ask my guardian" path wires into the FCM guardian-approval flow.
class InterventionScreen extends StatefulWidget {
  const InterventionScreen({super.key, this.decision, this.reasons, this.transactionId});

  final String? decision; // REVERIFY | GUARDIAN_REQUIRED — see DecisionValues
  final List<String>? reasons;
  final int? transactionId;

  @override
  State<InterventionScreen> createState() => _InterventionScreenState();
}

class _InterventionScreenState extends State<InterventionScreen> {
  bool _isProcessing = false;

  bool get _isGuardianRequired => widget.decision == DecisionValues.guardianRequired;

  Future<void> _reverifyWithFingerprint() async {
    setState(() => _isProcessing = true);
    // TODO (Aditya): call biometric_service.dart -> local_auth authenticate().
    // On success -> mark transaction as completed via a re-verify confirmation call.
    await Future.delayed(const Duration(milliseconds: 500));
    if (!mounted) return;
    setState(() => _isProcessing = false);
    context.go('/dashboard');
  }

  void _askGuardian() {
    // TODO (Aditya, Day 4): this triggers backend's trigger_guardian_request(),
    // which fires the FCM push. Navigate to a "waiting for guardian" state,
    // polling GET /api/transaction/{id}/status as a fallback if FCM is delayed.
    context.push('/guardian-approval');
  }

  @override
  Widget build(BuildContext context) {
    final reasons = widget.reasons ?? const ['Ye transaction aapke usual pattern se match nahi karti.'];

    return Scaffold(
      backgroundColor: Theme.of(context).colorScheme.surfaceContainerLowest,
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            children: [
              const Spacer(),
              Icon(
                _isGuardianRequired ? Icons.gpp_maybe_outlined : Icons.warning_amber_rounded,
                size: 72,
                color: _isGuardianRequired ? Colors.red : Colors.orange,
              ),
              const SizedBox(height: 20),
              Text(
                'Sure ho?',
                style: Theme.of(context).textTheme.headlineSmall,
                textAlign: TextAlign.center,
              ),
              const SizedBox(height: 12),
              Text(
                'Ye transaction aapke usual pattern se match nahi karti.',
                style: Theme.of(context).textTheme.bodyLarge,
                textAlign: TextAlign.center,
              ),
              const SizedBox(height: 16),
              // Reasons list — sourced from the backend's `reasons` array so the
              // explanation is never invented client-side.
              ...reasons.map((r) => Padding(
                    padding: const EdgeInsets.symmetric(vertical: 2),
                    child: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        const Icon(Icons.circle, size: 6),
                        const SizedBox(width: 8),
                        Text(r),
                      ],
                    ),
                  )),
              const Spacer(),
              if (!_isGuardianRequired) ...[
                SizedBox(
                  width: double.infinity,
                  child: FilledButton.icon(
                    onPressed: _isProcessing ? null : _reverifyWithFingerprint,
                    icon: const Icon(Icons.fingerprint),
                    label: const Padding(
                      padding: EdgeInsets.symmetric(vertical: 12),
                      child: Text('Re-verify with fingerprint'),
                    ),
                  ),
                ),
                const SizedBox(height: 10),
              ],
              SizedBox(
                width: double.infinity,
                child: OutlinedButton.icon(
                  onPressed: _isProcessing ? null : _askGuardian,
                  icon: const Icon(Icons.shield_outlined),
                  label: const Padding(
                    padding: EdgeInsets.symmetric(vertical: 12),
                    child: Text('Ask my guardian'),
                  ),
                ),
              ),
              const SizedBox(height: 8),
              TextButton(
                onPressed: () => context.go('/dashboard'),
                child: const Text('Cancel transaction'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
