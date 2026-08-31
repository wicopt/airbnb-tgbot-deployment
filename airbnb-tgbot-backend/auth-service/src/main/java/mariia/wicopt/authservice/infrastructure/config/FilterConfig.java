package mariia.wicopt.authservice.infrastructure.config;

import org.springframework.boot.web.servlet.FilterRegistrationBean;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class FilterConfig {

    @Bean
    public FilterRegistrationBean<ServiceKeyFilter> serviceKeyFilterRegistration(ServiceKeyFilter filter) {
        FilterRegistrationBean<ServiceKeyFilter> registration = new FilterRegistrationBean<>(filter);
        registration.addUrlPatterns("/api/auth/*");
        registration.setOrder(1);
        return registration;
    }
}