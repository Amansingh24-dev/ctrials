// lib/models/eligibility.dart
class EligibilityCheck {
  final int checkId;
  final int patientId;
  final int trialId;
  final double overallScore;
  final double confidenceScore;
  final String status;
  final String explanation;
  final Map<String, dynamic> evidence;
  final DateTime createdAt;

  EligibilityCheck({
    required this.checkId,
    required this.patientId,
    required this.trialId,
    required this.overallScore,
    required this.confidenceScore,
    required this.status,
    required this.explanation,
    required this.evidence,
    required this.createdAt,
  });

  factory EligibilityCheck.fromJson(Map<String, dynamic> json) {
    return EligibilityCheck(
      checkId: json['check_id'],
      patientId: json['patient_id'],
      trialId: json['trial_id'],
      overallScore: json['overall_score'].toDouble(),
      confidenceScore: json['confidence_score'].toDouble(),
      status: json['status'],
      explanation: json['explanation'],
      evidence: json['evidence'] as Map<String, dynamic>,
      createdAt: DateTime.parse(json['created_at']),
    );
  }
}
