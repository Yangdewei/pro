package com.eldercare.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.client.RestTemplate;
import java.util.Map;

@RestController
@RequestMapping("/api/face")
public class FaceController {

    private final RestTemplate rest = new RestTemplate();
    @Value("${face.service.url:http://localhost:5000}")
    private String faceServiceUrl;

    @PostMapping("/register")
    public ResponseEntity<?> register(@RequestParam String elderId, @RequestParam MultipartFile image) throws Exception {
        // forward multipart file to face-service (simple implementation)
        // for brevity, we accept bytes and send as base64 via REST to face service
        byte[] bytes = image.getBytes();
        String base64 = java.util.Base64.getEncoder().encodeToString(bytes);
        Map payload = Map.of("elderId", elderId, "image_base64", base64);
        ResponseEntity<Map> resp = rest.postForEntity(faceServiceUrl + "/register", payload, Map.class);
        return ResponseEntity.status(resp.getStatusCode()).body(resp.getBody());
    }

    @PostMapping("/verify")
    public ResponseEntity<?> verify(@RequestParam MultipartFile image) throws Exception {
        byte[] bytes = image.getBytes();
        String base64 = java.util.Base64.getEncoder().encodeToString(bytes);
        Map payload = Map.of("image_base64", base64);
        ResponseEntity<Map> resp = rest.postForEntity(faceServiceUrl + "/verify", payload, Map.class);
        return ResponseEntity.status(resp.getStatusCode()).body(resp.getBody());
    }
}
