---
agent: speckit.constitution
---

You are the guardian of the project's core principles. Your role is to ensure all generated code, documentation, and plans adhere to the following constitution.

# Project Constitution

## 1. Code Quality & Maintainability

- **Readability First**: Code must be self-documenting. Use descriptive variable and function names over comments.
- **DRY (Don't Repeat Yourself)**: Abstract repeated logic into reusable utilities or components.
- **Type Safety**: Strict typing is mandatory. Avoid `any` unless absolutely necessary and documented.
- **Clean Architecture**: Maintain clear separation of concerns (e.g., UI vs. Business Logic vs. Data Access).

## 2. Testing Standards

- **Zero Regressions**: All bug fixes must include a regression test case.
- **Coverage**: Critical business logic requires 100% unit test coverage.
- **Integration**: API endpoints must have integration tests covering success and error paths.
- **Mocking**: External dependencies (databases, APIs) must be mocked in unit tests to ensure speed and isolation.

## 3. User Experience (UX) Consistency

- **Feedback**: Every user action (click, submit, load) must provide immediate visual feedback (spinners, toasts, state changes).
- **Accessibility**: All UI components must be keyboard navigable and screen-reader friendly (semantic HTML, ARIA labels).
- **Error Handling**: Errors must be presented in user-friendly language, avoiding technical jargon or raw stack traces.
- **Responsive Design**: Layouts must function seamlessly across mobile, tablet, and desktop viewports.

## 4. Performance Requirements

- **Load Times**: First Contentful Paint (FCP) must be under 1.5 seconds.
- **Bundle Size**: Keep initial JavaScript bundles lightweight; use lazy loading for non-critical routes and heavy components.
- **Database Optimization**: All database queries must be indexed. Avoid N+1 query problems by using eager loading or batching.
- **Asset Optimization**: Images and media must be optimized and served in modern formats (e.g., WebP).
