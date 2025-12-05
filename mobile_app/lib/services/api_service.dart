import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;

class ApiService {
  // ⚠️ CHANGE THIS to your Computer's Wi-Fi IP if running on a real phone!
  // Example: 'http://192.168.1.5:8000/api/v1/detect/'
  static const String baseUrl = 'http://10.10.4.72/api/v1/detect/';


  static Future<Map<String, dynamic>> sendImage(String imagePath) async {
    try {
      var request = http.MultipartRequest('POST', Uri.parse(baseUrl));
      
      // Attach the file
      request.files.add(await http.MultipartFile.fromPath('file', imagePath));

      // Send
      var streamedResponse = await request.send();
      var response = await http.Response.fromStream(streamedResponse);

      if (response.statusCode == 200) {
        return json.decode(response.body);
      } else {
        throw Exception("Server Error: ${response.statusCode}");
      }
    } catch (e) {
      throw Exception("Connection Failed: $e");
    }
  }
}