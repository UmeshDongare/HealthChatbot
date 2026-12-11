# Android App Development Guide for Health Chatbot

## Option 1: WebView App (Easiest - Recommended)

Create a simple Android app that loads your web application in a WebView.

### Steps:

1. **Install Android Studio**
   - Download from: https://developer.android.com/studio
   - Install and set up Android SDK

2. **Create New Project**
   - File → New → New Project
   - Select "Empty Activity"
   - Name: HealthChatbot
   - Language: Java or Kotlin
   - Minimum SDK: API 21 (Android 5.0)

3. **Update MainActivity.java (or MainActivity.kt)**

**For Java:**
```java
package com.yourpackage.healthchatbot;

import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    private WebView webView;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        webView = findViewById(R.id.webview);
        WebSettings webSettings = webView.getSettings();
        webSettings.setJavaScriptEnabled(true);
        webSettings.setDomStorageEnabled(true);
        webSettings.setLoadWithOverviewMode(true);
        webSettings.setUseWideViewPort(true);
        
        // Load your deployed website URL
        webView.loadUrl("https://your-app-name.onrender.com");
        
        webView.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, String url) {
                view.loadUrl(url);
                return true;
            }
        });
    }

    @Override
    public void onBackPressed() {
        if (webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }
}
```

**For Kotlin:**
```kotlin
package com.yourpackage.healthchatbot

import android.os.Bundle
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {
    private lateinit var webView: WebView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        webView = findViewById(R.id.webview)
        val webSettings: WebSettings = webView.settings
        webSettings.javaScriptEnabled = true
        webSettings.domStorageEnabled = true
        webSettings.loadWithOverviewMode = true
        webSettings.useWideViewPort = true
        
        // Load your deployed website URL
        webView.loadUrl("https://your-app-name.onrender.com")
        
        webView.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView?, url: String?): Boolean {
                view?.loadUrl(url ?: "")
                return true
            }
        }
    }

    override fun onBackPressed() {
        if (webView.canGoBack()) {
            webView.goBack()
        } else {
            super.onBackPressed()
        }
    }
}
```

4. **Update activity_main.xml**
```xml
<?xml version="1.0" encoding="utf-8"?>
<RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <WebView
        android:id="@+id/webview"
        android:layout_width="match_parent"
        android:layout_height="match_parent" />

</RelativeLayout>
```

5. **Update AndroidManifest.xml**
```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />

<application
    android:usesCleartextTraffic="true"
    ...>
```

6. **Build APK**
   - Build → Build Bundle(s) / APK(s) → Build APK(s)
   - APK will be in: `app/build/outputs/apk/debug/app-debug.apk`

---

## Option 2: Native Android App with API Integration

Create a native Android app that calls your Flask API.

### Architecture:
- Android App (Java/Kotlin)
- Calls your Flask API endpoints
- Custom UI with RecyclerView for chat

### Key Files Needed:

**API Service (Retrofit)**
```kotlin
interface HealthApi {
    @POST("/predict")
    suspend fun predict(
        @Body request: PredictionRequest
    ): Response<PredictionResponse>
    
    @GET("/download_report")
    suspend fun downloadReport(): Response<ResponseBody>
}
```

**Data Classes**
```kotlin
data class PredictionRequest(
    val name: String,
    val age: String,
    val gender: String,
    val message: String
)

data class PredictionResponse(
    val response: String
)
```

---

## Option 3: React Native App (Cross-Platform)

Create a React Native app that can run on both Android and iOS.

### Steps:

1. **Install React Native**
```bash
npx react-native@latest init HealthChatbot
cd HealthChatbot
```

2. **Create Chat Component**
```javascript
import React, { useState } from 'react';
import { View, Text, TextInput, Button, FlatList } from 'react-native';

const HealthChatbot = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const API_URL = 'https://your-app-name.onrender.com';

  const sendMessage = async () => {
    // Add user message
    setMessages([...messages, { text: input, user: true }]);
    
    // Call API
    const response = await fetch(`${API_URL}/predict`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: 'User',
        age: '25',
        gender: 'M',
        message: input
      })
    });
    
    const data = await response.json();
    setMessages([...messages, { text: input, user: true }, 
                           { text: data.response, user: false }]);
    setInput('');
  };

  return (
    <View>
      <FlatList
        data={messages}
        renderItem={({ item }) => (
          <Text>{item.user ? 'You: ' : 'Bot: '}{item.text}</Text>
        )}
      />
      <TextInput value={input} onChangeText={setInput} />
      <Button title="Send" onPress={sendMessage} />
    </View>
  );
};
```

3. **Run on Android**
```bash
npx react-native run-android
```

---

## Option 4: Flutter App (Cross-Platform)

Create a Flutter app with a beautiful UI.

### Steps:

1. **Install Flutter**
```bash
flutter create health_chatbot
cd health_chatbot
```

2. **Main App Structure**
```dart
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';

void main() => runApp(HealthChatbotApp());

class HealthChatbotApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: ChatScreen(),
    );
  }
}

class ChatScreen extends StatefulWidget {
  @override
  _ChatScreenState createState() => _ChatScreenState();
}

class _ChatScreenState extends State<ChatScreen> {
  final TextEditingController _controller = TextEditingController();
  List<ChatMessage> _messages = [];

  Future<void> _sendMessage() async {
    String text = _controller.text;
    _controller.clear();
    
    setState(() {
      _messages.add(ChatMessage(text: text, isUser: true));
    });

    final response = await http.post(
      Uri.parse('https://your-app-name.onrender.com/predict'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({
        'name': 'User',
        'age': '25',
        'gender': 'M',
        'message': text,
      }),
    );

    final data = jsonDecode(response.body);
    setState(() {
      _messages.add(ChatMessage(text: data['response'], isUser: false));
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Health Assistant')),
      body: Column(
        children: [
          Expanded(
            child: ListView.builder(
              itemCount: _messages.length,
              itemBuilder: (context, index) => _messages[index],
            ),
          ),
          TextField(
            controller: _controller,
            decoration: InputDecoration(
              hintText: 'Enter symptoms...',
              suffixIcon: IconButton(
                icon: Icon(Icons.send),
                onPressed: _sendMessage,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
```

---

## Quick Start: WebView App (5 minutes)

**Simplest approach - Just wrap your website!**

1. Create Android project in Android Studio
2. Replace MainActivity with WebView code above
3. Update URL to your Render deployment
4. Build APK
5. Install on phone

**No backend changes needed!** Your existing Flask app works as-is.

---

## Recommended Approach

For quick deployment: **Option 1 (WebView App)**
- Fastest to build (30 minutes)
- No code changes needed
- Works with your existing Flask app
- Easy to update (just redeploy web app)

For better UX: **Option 3 (React Native)** or **Option 4 (Flutter)**
- Better performance
- Native feel
- Offline capabilities possible
- More customization

---

## Tips

1. **Replace URL**: Change `https://your-app-name.onrender.com` to your actual deployment URL
2. **API Testing**: Test your API endpoints with Postman first
3. **Error Handling**: Add proper error handling for network issues
4. **Loading States**: Show loading indicators while API calls are in progress
5. **Permissions**: Don't forget INTERNET permission in manifest

