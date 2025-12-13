package com.eldercare.repository;

import com.eldercare.entity.Elder;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ElderRepository extends JpaRepository<Elder, Long> {
}
