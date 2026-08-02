import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'package:securezone_ai/main.dart';

// Owner: Palak, extended by whoever builds each screen.
// This is a smoke test — confirms the app boots without throwing. Add real
// widget tests per screen as they stabilize (Day 5+ per docs/DEPENDENCY_PLAN.md).
void main() {
  testWidgets('App boots and shows the splash screen', (WidgetTester tester) async {
    await tester.pumpWidget(const ProviderScope(child: SecureZoneApp()));

    // Splash screen shows the app name before navigating.
    expect(find.text('SecureZone AI'), findsOneWidget);
  });
}
