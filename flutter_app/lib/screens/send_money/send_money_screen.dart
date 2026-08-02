import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

// Owner: Mannat. Day 1 (mock) -> Day 3 (connected to real FastAPI endpoint).
class SendMoneyScreen extends StatefulWidget {
  const SendMoneyScreen({super.key});

  @override
  State<SendMoneyScreen> createState() => _SendMoneyScreenState();
}

class _SendMoneyScreenState extends State<SendMoneyScreen> {
  final _formKey = GlobalKey<FormState>();
  final _recipientController = TextEditingController();
  final _amountController = TextEditingController();
  final _pinController = TextEditingController();
  bool _isSubmitting = false;

  @override
  void dispose() {
    _recipientController.dispose();
    _amountController.dispose();
    _pinController.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() => _isSubmitting = true);

    // TODO (Mannat, Day 3): call TransactionRepository.initiate() here, passing
    // current GPS from LocationService (Raghav) and read the `decision` field.
    // On ALLOW -> go to a success state.
    // On REVERIFY / GUARDIAN_REQUIRED -> context.push('/intervention', extra: response).
    await Future.delayed(const Duration(milliseconds: 600)); // placeholder mock delay

    if (!mounted) return;
    setState(() => _isSubmitting = false);
    context.push('/intervention');
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Send Money')),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              TextFormField(
                controller: _recipientController,
                decoration: const InputDecoration(labelText: 'Recipient (UPI ID / name)'),
                validator: (v) => (v == null || v.trim().isEmpty) ? 'Enter a recipient' : null,
              ),
              const SizedBox(height: 16),
              TextFormField(
                controller: _amountController,
                decoration: const InputDecoration(labelText: 'Amount (₹)', prefixText: '₹ '),
                keyboardType: TextInputType.number,
                validator: (v) {
                  final n = double.tryParse(v ?? '');
                  if (n == null || n <= 0) return 'Enter a valid amount';
                  return null;
                },
              ),
              const SizedBox(height: 16),
              TextFormField(
                controller: _pinController,
                decoration: const InputDecoration(labelText: 'UPI PIN'),
                obscureText: true,
                keyboardType: TextInputType.number,
                maxLength: 6,
                validator: (v) => (v == null || v.length < 4) ? 'Enter your PIN' : null,
              ),
              const SizedBox(height: 12),
              FilledButton(
                onPressed: _isSubmitting ? null : _submit,
                child: Padding(
                  padding: const EdgeInsets.symmetric(vertical: 14),
                  child: _isSubmitting
                      ? const SizedBox(
                          height: 20, width: 20,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Text('Send'),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
