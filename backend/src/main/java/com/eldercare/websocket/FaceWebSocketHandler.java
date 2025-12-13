package com.eldercare.websocket;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.web.socket.handler.TextWebSocketHandler;
import org.springframework.web.socket.WebSocketSession;
import org.springframework.web.socket.TextMessage;
import org.springframework.web.client.RestTemplate;
import org.springframework.http.ResponseEntity;
import java.util.Map;

public class FaceWebSocketHandler extends TextWebSocketHandler {
    private final RestTemplate rest;
    private final String faceServiceUrl;
    private final ObjectMapper mapper = new ObjectMapper();

    public FaceWebSocketHandler(RestTemplate rest) {
        this.rest = rest;
        String svc = System.getProperty("face.service.url");
        if (svc == null || svc.isBlank()) svc = "http://localhost:5000";
        this.faceServiceUrl = svc;
    }

    @Override
    public void handleTextMessage(WebSocketSession session, TextMessage message) throws Exception {
        String payload = message.getPayload();
        Map body = mapper.readValue(payload, Map.class);
        ResponseEntity<Map> resp = rest.postForEntity(faceServiceUrl + "/verify", body, Map.class);
        String reply = mapper.writeValueAsString(resp.getBody());
        session.sendMessage(new TextMessage(reply));
    }
}
