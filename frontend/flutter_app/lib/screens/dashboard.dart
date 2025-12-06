// lib/screens/dashboard.dart
import 'package:flutter/material.dart';
import '../widgets/left_nav.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({Key? key}) : super(key: key);

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  int _selectedIndex = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Row(
        children: [
          LeftNav(
            selectedIndex: _selectedIndex,
            onItemSelected: (index) {
              setState(() => _selectedIndex = index);
            },
          ),
          Expanded(
            child: _buildContent(),
          ),
        ],
      ),
    );
  }

  Widget _buildContent() {
    switch (_selectedIndex) {
      case 0:
        return _buildDashboardContent();
      case 1:
        return _buildAnalysisContent();
      case 2:
        return _buildPatientsContent();
      case 3:
        return _buildTrialsContent();
      case 4:
        return _buildHistoryContent();
      default:
        return const Center(child: Text('Unknown'));
    }
  }

  Widget _buildDashboardContent() {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(20),
      child: Column(
        children: [
          const Text(
            'Clinical Trial Eligibility Dashboard',
            style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
          ),
          const SizedBox(height: 30),
          GridView.count(
            crossAxisCount: 2,
            shrinkWrap: true,
            children: [
              _buildStatCard('Total Patients', '125', Colors.blue),
              _buildStatCard('Active Trials', '18', Colors.green),
              _buildStatCard('Checks Completed', '342', Colors.orange),
              _buildStatCard('Eligible Patients', '89', Colors.purple),
            ],
          ),
          const SizedBox(height: 30),
          ElevatedButton(
            onPressed: () => _showUploadDialog(),
            child: const Text('New Eligibility Check'),
          ),
        ],
      ),
    );
  }

  Widget _buildStatCard(String label, String value, Color color) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text(label),
            const SizedBox(height: 10),
            Text(
              value,
              style: TextStyle(fontSize: 32, color: color, fontWeight: FontWeight.bold),
            ),
          ],
        ),
      ),
    );
  }

  void _showUploadDialog() {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Upload Documents'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            ElevatedButton(
              onPressed: () {
                // Handle patient PDF upload
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(content: Text('Upload patient PDF')),
                );
              },
              child: const Text('Select Patient PDF'),
            ),
            const SizedBox(height: 10),
            ElevatedButton(
              onPressed: () {
                // Handle trial PDF upload
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(content: Text('Upload trial PDF')),
                );
              },
              child: const Text('Select Trial PDF'),
            ),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('Cancel'),
          ),
          ElevatedButton(
            onPressed: () {
              // Submit
              Navigator.pop(context);
            },
            child: const Text('Check Eligibility'),
          ),
        ],
      ),
    );
  }

  Widget _buildAnalysisContent() {
    return const Center(child: Text('Analysis Screen'));
  }

  Widget _buildPatientsContent() {
    return const Center(child: Text('Patients Screen'));
  }

  Widget _buildTrialsContent() {
    return const Center(child: Text('Trials Screen'));
  }

  Widget _buildHistoryContent() {
    return const Center(child: Text('History Screen'));
  }
}
