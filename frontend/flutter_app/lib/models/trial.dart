// lib/models/trial.dart
class Trial {
  final int id;
  final String trialId;
  final String title;
  final String? condition;
  final String? phase;
  final List<String>? inclusionCriteria;
  final List<String>? exclusionCriteria;
  final DateTime createdAt;

  Trial({
    required this.id,
    required this.trialId,
    required this.title,
    this.condition,
    this.phase,
    this.inclusionCriteria,
    this.exclusionCriteria,
    required this.createdAt,
  });

  factory Trial.fromJson(Map<String, dynamic> json) {
    return Trial(
      id: json['id'],
      trialId: json['trial_id'],
      title: json['title'],
      condition: json['condition'],
      phase: json['phase'],
      inclusionCriteria: List<String>.from(json['inclusion_criteria'] ?? []),
      exclusionCriteria: List<String>.from(json['exclusion_criteria'] ?? []),
      createdAt: DateTime.parse(json['created_at']),
    );
  }
}
