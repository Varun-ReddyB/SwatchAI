import 'package:eco_snap/main.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('SwachhAI app loads', (WidgetTester tester) async {
    // Build the app
    await tester.pumpWidget(const SwatchhAIApp());

    // Let initial frames render
    await tester.pump();

    // Verify MaterialApp is loaded
    expect(find.byType(MaterialApp), findsOneWidget);
  });
}
