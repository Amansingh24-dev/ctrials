// lib/main.dart
import 'package:flutter/material.dart';
import 'screens/dashboard.dart';
import 'utils/theme.dart';

void main() {
  runApp(const ClinicalTrialApp());
}

class ClinicalTrialApp extends StatelessWidget {
  const ClinicalTrialApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Clinical Trial Eligibility',
      theme: AppTheme.lightTheme,
      darkTheme: AppTheme.darkTheme,
      themeMode: ThemeMode.system,
      home: const DashboardScreen(),
    );
  }
}
