import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'config/router.dart';
import 'config/theme.dart';

// Owner: Mannat (app shell) + Aditya (Firebase init goes here on Day 4)
void main() {
  // TODO (Day 4, Aditya): await Firebase.initializeApp() before runApp,
  // and register the background FCM handler here.
  runApp(const ProviderScope(child: SecureZoneApp()));
}

class SecureZoneApp extends ConsumerWidget {
  const SecureZoneApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return MaterialApp.router(
      title: 'SecureZone AI',
      theme: appLightTheme,
      darkTheme: appDarkTheme,
      themeMode: ThemeMode.system,
      routerConfig: appRouter,
      debugShowCheckedModeBanner: false,
    );
  }
}
