import 'package:flutter/material.dart';

// Owner: Aditya. Day 4 deliverable — runs on the SECOND device/emulator.
// Receives the FCM push, shows Approve/Deny, calls POST /api/guardian/respond.
// Also needs a polling/manual-refresh fallback per the plan's Day 4 note
// ("FCM has polling/manual fallback").
class GuardianApprovalScreen extends StatefulWidget {
  const GuardianApprovalScreen({
    super.key,
    this.requesterName,
    this.amount,
    this.location,
    this.guardianRequestId,
  });

  final String? requesterName;
  final double? amount;
  final String? location;
  final int? guardianRequestId;

  @override
  State<GuardianApprovalScreen> createState() => _GuardianApprovalScreenState();
}

class _GuardianApprovalScreenState extends State<GuardianApprovalScreen> {
  bool _isResponding = false;
  String? _resultStatus; // "approved" | "denied" | null

  Future<void> _respond(String action) async {
    setState(() => _isResponding = true);
    // TODO (Aditya): call GuardianRepository.respond(guardianRequestId, action)
    // -> POST /api/guardian/respond with { guardian_request_id, action }.
    await Future.delayed(const Duration(milliseconds: 500));
    if (!mounted) return;
    setState(() {
      _isResponding = false;
      _resultStatus = action == 'approve' ? 'approved' : 'denied';
    });
  }

  @override
  Widget build(BuildContext context) {
    final name = widget.requesterName ?? 'Rohan';
    final amount = widget.amount ?? 5000;
    final location = widget.location ?? 'ek anjaan location';

    if (_resultStatus != null) {
      return Scaffold(
        body: Center(
          child: Text(
            _resultStatus == 'approved' ? 'Approved ✅' : 'Denied ❌',
            style: Theme.of(context).textTheme.headlineMedium,
          ),
        ),
      );
    }

    return Scaffold(
      appBar: AppBar(title: const Text('Guardian Approval')),
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Icon(Icons.notifications_active_outlined, size: 56),
            const SizedBox(height: 16),
            Text(
              '$name ₹$amount bhejna chahta hai, $location se.',
              style: Theme.of(context).textTheme.titleMedium,
              textAlign: TextAlign.center,
            ),
            const SizedBox(height: 32),
            Row(
              children: [
                Expanded(
                  child: OutlinedButton(
                    onPressed: _isResponding ? null : () => _respond('deny'),
                    child: const Padding(
                      padding: EdgeInsets.symmetric(vertical: 12),
                      child: Text('Deny'),
                    ),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: FilledButton(
                    onPressed: _isResponding ? null : () => _respond('approve'),
                    child: const Padding(
                      padding: EdgeInsets.symmetric(vertical: 12),
                      child: Text('Approve'),
                    ),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
