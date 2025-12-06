// lib/models/patient.dart
class Patient {
  final int id;
  final String mrn;
  final String? name;
  final int? age;
  final String? gender;
  final List<String>? medications;
  final List<String>? conditions;
  final Map<String, dynamic>? labValues;
  final DateTime createdAt;

  Patient({
    required this.id,
    required this.mrn,
    this.name,
    this.age,
    this.gender,
    this.medications,
    this.conditions,
    this.labValues,
    required this.createdAt,
  });

  factory Patient.fromJson(Map<String, dynamic> json) {
    return Patient(
      id: json['id'],
      mrn: json['mrn'],
      name: json['name'],
      age: json['age'],
      gender: json['gender'],
      medications: List<String>.from(json['medications'] ?? []),
      conditions: List<String>.from(json['conditions'] ?? []),
      labValues: json['lab_values'] as Map<String, dynamic>?,
      createdAt: DateTime.parse(json['created_at']),
    );
  }
}
