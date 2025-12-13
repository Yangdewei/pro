package com.eldercare.entity;

import jakarta.persistence.*;

@Entity
public class Elder {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;
    private Integer age;
    private String faceId; // reference to face-service stored face id or filename

    // getters/setters
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public Integer getAge() { return age; }
    public void setAge(Integer age) { this.age = age; }
    public String getFaceId() { return faceId; }
    public void setFaceId(String faceId) { this.faceId = faceId; }
}
