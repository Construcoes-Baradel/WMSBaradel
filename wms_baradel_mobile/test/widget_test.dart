import 'package:flutter_test/flutter_test.dart';

import 'package:wms_baradel_mobile/main.dart';

void main() {
  testWidgets('WMS Baradel Mobile inicia corretamente', (
    WidgetTester tester,
  ) async {
    await tester.pumpWidget(const WmsBaradelApp());

    expect(find.text('WMS Baradel Mobile'), findsOneWidget);
  });
}
