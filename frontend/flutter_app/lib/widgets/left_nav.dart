// lib/widgets/left_nav.dart
import 'package:flutter/material.dart';

class LeftNav extends StatelessWidget {
  final int selectedIndex;
  final Function(int) onItemSelected;

  const LeftNav({
    Key? key,
    required this.selectedIndex,
    required this.onItemSelected,
  }) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Container(
      width: 250,
      color: Colors.grey,
      child: ListView(
        children: [
          const SizedBox(height: 20),
          Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: const [
                Text(
                  'Clinical Trial',
                  style: TextStyle(color: Colors.white, fontSize: 20, fontWeight: FontWeight.bold),
                ),
                Text(
                  'Eligibility',
                  style: TextStyle(color: Colors.blue, fontSize: 20, fontWeight: FontWeight.bold),
                ),
              ],
            ),
          ),
          const Divider(color: Colors.white24),
          _buildNavItem('Dashboard', Icons.dashboard, 0),
          _buildNavItem('Analysis', Icons.analytics, 1),
          _buildNavItem('Patients', Icons.people, 2),
          _buildNavItem('Trials', Icons.science, 3),
          _buildNavItem('History', Icons.history, 4),
        ],
      ),
    );
  }

  Widget _buildNavItem(String label, IconData icon, int index) {
    return ListTile(
      leading: Icon(icon, color: selectedIndex == index ? Colors.blue : Colors.white),
      title: Text(
        label,
        style: TextStyle(
          color: selectedIndex == index ? Colors.blue : Colors.white,
          fontWeight: selectedIndex == index ? FontWeight.bold : FontWeight.normal,
        ),
      ),
      onTap: () => onItemSelected(index),
      selected: selectedIndex == index,
      selectedTileColor: Colors.blue.withOpacity(0.1),
    );
  }
}
