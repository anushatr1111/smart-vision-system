import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';
import 'package:flutter/material.dart';

class ResultScreen extends StatelessWidget {
  final String imagePath;
  final Map<String, dynamic> data;

  const ResultScreen({super.key, required this.imagePath, required this.data});

  @override
  Widget build(BuildContext context) {
    final String mode = data['mode'] ?? 'unknown';
    final List objects = data['objects'] ?? [];
    final String? thermalBase64 = data['processed_image_base64'];

    return Scaffold(
      appBar: AppBar(title: Text("Analysis: ${mode.toUpperCase()}")),
      backgroundColor: Colors.grey[900],
      body: SingleChildScrollView(
        child: Column(
          children: [
            // 1. Image Display
            SizedBox(
              height: 400,
              width: double.infinity,
              child: mode == 'night' && thermalBase64 != null
                  ? Image.memory(
                      base64Decode(thermalBase64),
                      fit: BoxFit.cover,
                    )
                  : Image.file(
                      File(imagePath),
                      fit: BoxFit.cover,
                    ),
            ),
            
            // 2. Status Bar
            Container(
              padding: const EdgeInsets.all(16),
              color: mode == 'night' ? Colors.orange[900] : Colors.blue[900],
              width: double.infinity,
              child: Text(
                data['message'] ?? "Scan Complete",
                style: const TextStyle(color: Colors.white, fontSize: 16, fontWeight: FontWeight.bold),
                textAlign: TextAlign.center,
              ),
            ),

            // 3. Object List
            Padding(
              padding: const EdgeInsets.all(16.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    "Detected Objects (${objects.length})",
                    style: const TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.bold),
                  ),
                  const SizedBox(height: 10),
                  ...objects.map((obj) => Card(
                    color: Colors.grey[800],
                    child: ListTile(
                      leading: Icon(
                        mode == 'night' ? Icons.local_fire_department : Icons.wb_sunny,
                        color: Colors.white,
                      ),
                      title: Text(
                        obj['object'],
                        style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
                      ),
                      subtitle: Text(
                        "Confidence: ${(obj['confidence'] * 100).toInt()}%",
                        style: const TextStyle(color: Colors.grey),
                      ),
                    ),
                  )),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}