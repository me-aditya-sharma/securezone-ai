import 'package:go_router/go_router.dart';

import '../screens/splash/splash_screen.dart';
import '../screens/onboarding/onboarding_screen.dart';
import '../screens/dashboard/dashboard_screen.dart';
import '../screens/dashboard/trusted_zones_map_screen.dart';
import '../screens/send_money/send_money_screen.dart';
import '../screens/intervention/intervention_screen.dart';
import '../screens/guardian/guardian_approval_screen.dart';

// Owner: Mannat. Add new routes here as screens land — one source of truth
// for navigation, matches the 6-screen list in the implementation plan.
final GoRouter appRouter = GoRouter(
  initialLocation: '/',
  routes: [
    GoRoute(path: '/', builder: (context, state) => const SplashScreen()),
    GoRoute(path: '/onboarding', builder: (context, state) => const OnboardingScreen()),
    GoRoute(path: '/dashboard', builder: (context, state) => const DashboardScreen()),
    GoRoute(path: '/trusted-zones', builder: (context, state) => const TrustedZonesMapScreen()),
    GoRoute(path: '/send-money', builder: (context, state) => const SendMoneyScreen()),
    GoRoute(path: '/intervention', builder: (context, state) => const InterventionScreen()),
    GoRoute(path: '/guardian-approval', builder: (context, state) => const GuardianApprovalScreen()),
  ],
);
