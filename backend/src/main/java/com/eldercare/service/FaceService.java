package com.eldercare.service;

public interface FaceService {
    // abstraction for future internal implementation
    String registerFace(Long elderId, byte[] image);
    Long identifyFace(byte[] image);
}
