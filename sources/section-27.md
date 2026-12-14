# Topic 27: REST APIs and Third-Party API Integration

This is one of the **highest-priority topics for your AI Engineer interview**, especially because you already work with Django, FastAPI, Anthropic Claude, AWS Bedrock, Redis Streams, WebSockets and SSE.

The interviewer may expect you to know how to develop APIs, integrate external services, handle authentication, manage asynchronous requests and build reliable communication between different systems.

# Part A: API Fundamentals

## 27.1 What is an API?

API stands for **Application Programming Interface**.

It allows two software applications to communicate through a defined interface.

### Layman's example

Imagine visiting a restaurant.

| Restaurant | Software application |
|---|---|
| Customer | Client |
| Waiter | API |
| Kitchen | Backend |
| Menu | API documentation |
| Food order | Request |
| Prepared food | Response |

The customer does not need to understand how the kitchen prepares the food. Similarly, a frontend application does not need to understand the internal implementation of the backend.

It communicates through an API.

### Example from your application

```text
Next.js Frontend
        ↓
     Django API
        ↓
  FastAPI Microservice
        ↓
 Anthropic / AWS Bedrock
        ↓
   Generated Answer
        ↓
      Frontend
```

Each component communicates with another through a defined interface.

---

## 27.2 Types of APIs

| API type | Meaning | Example |
|---|---|---|
| Public API | Available to external developers under defined conditions | Weather API |
| Private API | Used internally within an organization | Internal document processing service |
| Partner API | Available to authorized business partners | Payment integration |
| Composite API | Combines multiple operations into one interface | Consolidated business dashboard API |

APIs are not necessarily web-based. Python libraries, operating systems and databases also expose programming interfaces.

In this lesson, we primarily focus on web APIs.

---

## 27.3 What is an API endpoint?

An endpoint is an address through which a client accesses an API resource or operation.

```http
GET /api/documents/101
```

| Component | Value |
|---|---|
| HTTP method | GET |
| Resource | documents |
| Resource identifier | 101 |

Examples from a legal technology application:

```http
GET    /api/cases
POST   /api/cases
GET    /api/cases/101
PATCH  /api/cases/101
DELETE /api/cases/101
POST   /api/interact
GET    /api/interact/sessions/101
POST   /api/interact/sessions/101/cancel
```

The HTTP method and path together identify the requested operation.

---

## 27.4 What is an API contract?

An API contract defines how a client and server communicate.

It specifies:

- Endpoint and HTTP method.
- Required and optional parameters.
- Request and response schemas.
- Authentication requirements.
- Error responses.
- Rate limits and relevant behavior.

### Example

Request:

```http
POST /api/contracts
Content-Type: application/json
```

```json
{
  "title": "Rental Agreement",
  "contract_type": "Lease",
  "expiry_date": "2027-12-31"
}
```

Response:

```json
{
  "id": 101,
  "title": "Rental Agreement",
  "status": "draft"
}
```

As long as the backend maintains the agreed API contract, its internal implementation can change without necessarily breaking the frontend.

---

# Part B: REST APIs

## 27.5 What is REST?

REST stands for **Representational State Transfer**.

It is an architectural style for designing distributed systems, commonly implemented through HTTP APIs.

REST APIs typically organize information around **resources**.

Examples of resources include users, documents, contracts, cases, invoices, employees and transactions.

Each resource can be accessed through an appropriate URI.

```http
/api/users/101
/api/documents/501
/api/contracts/201
```

JSON is commonly used to represent resources, but REST does not require JSON.

---

## 27.6 Six principles of REST

| Principle | Explanation |
|---|---|
| Client-server | Separates the client interface from backend responsibilities |
| Statelessness | Each request contains the information needed to process it |
| Cacheability | Responses indicate whether they can be cached |
| Uniform interface | Resources are accessed through consistent interfaces |
| Layered system | Intermediaries such as gateways and load balancers can exist |
| Code on demand | Optional ability to deliver executable code to clients |

### What is statelessness?

Suppose a frontend sends:

```http
GET /api/documents/101
Authorization: Bearer <access-token>
```

The request contains the authentication information and resource identifier required for processing.

The server does not need to remember the previous HTTP request to understand this request.

**Statelessness does not mean the server cannot use a database.** Resource data, user accounts and application state can still be persisted.

---

## 27.7 REST and CRUD operations

CRUD stands for Create, Read, Update and Delete.

| CRUD operation | HTTP method | Example |
|---|---|---|
| Create | POST | `/api/contracts` |
| Read | GET | `/api/contracts/101` |
| Update completely | PUT | `/api/contracts/101` |
| Update partially | PATCH | `/api/contracts/101` |
| Delete | DELETE | `/api/contracts/101` |

### POST — Create a contract

```json
{
  "title": "Rental Agreement",
  "status": "draft"
}
```

### PATCH — Update only the status

```json
{
  "status": "approved"
}
```

### PUT — Replace the resource representation

```json
{
  "title": "Rental Agreement",
  "status": "approved",
  "contract_type": "Lease"
}
```

The exact replacement behavior must be defined by the API contract.

---

## 27.8 PUT vs PATCH

| PUT | PATCH |
|---|---|
| Typically replaces the resource representation | Applies partial modifications |
| Generally requires the complete representation | Usually requires only changes |
| Idempotent by HTTP semantics | Not necessarily idempotent |
| Suitable for complete replacement | Suitable for updating selected fields |

Example:

```http
PATCH /api/users/101
```

```json
{
  "first_name": "Sanika"
}
```

Only the specified field needs to be updated under this API's patch contract.

---

## 27.9 What is idempotency?

An operation is idempotent when repeating the same request has the same intended effect as performing it once.

| HTTP method | Idempotent by standard semantics? |
|---|---|
| GET | Yes |
| HEAD | Yes |
| PUT | Yes |
| DELETE | Yes |
| OPTIONS | Yes |
| POST | Not necessarily |
| PATCH | Not necessarily |

### Example

```http
DELETE /api/documents/101
```

Executing the request twice does not delete two different documents.

The second request might return `404`, but the intended final state remains the same.

### Why does this matter for AI applications?

Suppose a user submits a large document analysis job.

The server creates the job, but the network connection fails before the client receives the response.

The client retries the request.

Without idempotency, two expensive LLM jobs might be created.

We will address idempotency keys later in this lesson.

---

# Part C: REST vs SOAP vs GraphQL vs gRPC

## 27.10 What is SOAP?

SOAP stands for **Simple Object Access Protocol**.

It is a structured messaging protocol that uses XML.

Example:

```xml
<soap:Envelope>
    <soap:Body>
        <GetEmployee>
            <EmployeeId>101</EmployeeId>
        </GetEmployee>
    </soap:Body>
</soap:Envelope>
```

SOAP remains relevant in certain banking, insurance, government and enterprise integrations.

It is often associated with formal service contracts defined using WSDL.

---

## 27.11 What is GraphQL?

GraphQL is an API query language and execution system that allows clients to request specific fields.

Suppose a user resource contains:

```json
{
  "id": 101,
  "name": "Amit",
  "email": "amit@example.com",
  "department": "IT",
  "salary": 50000
}
```

The frontend only needs the name and department.

GraphQL query:

```graphql
query {
  employee(id: 101) {
    name
    department
  }
}
```

Response:

```json
{
  "data": {
    "employee": {
      "name": "Amit",
      "department": "IT"
    }
  }
}
```

GraphQL can reduce unnecessary data transfer, although authorization, query complexity, caching and nested database access require careful implementation.

---

## 27.12 What is gRPC?

gRPC is a remote procedure call framework commonly used for communication between backend services.

It commonly uses:

- Protocol Buffers for message definitions.
- HTTP/2 for communication.
- Generated client and server interfaces.
- Unary and streaming operations.

Example Protocol Buffer definition:

```protobuf
syntax = "proto3";

service DocumentService {
    rpc GetDocument (DocumentRequest)
        returns (DocumentResponse);
}

message DocumentRequest {
    string document_id = 1;
}

message DocumentResponse {
    string title = 1;
    string content = 2;
}
```

Rather than manually constructing HTTP requests, clients can invoke generated service methods.

---

## 27.13 API architecture comparison

| Feature | REST | SOAP | GraphQL | gRPC |
|---|---|---|---|---|
| Primary approach | Resources | XML messages | Client-defined queries | Remote procedure calls |
| Common format | JSON | XML | JSON responses | Protocol Buffers |
| Human readability | High | Moderate | High | Lower for binary messages |
| Browser integration | Convenient | Possible | Convenient | May require additional support |
| Strong schema support | OpenAPI, optional | WSDL | GraphQL schema | Protobuf schema |
| Streaming | Supported through appropriate HTTP mechanisms | Implementation-dependent | Subscriptions and other mechanisms | Native RPC streaming |
| Typical use | Web applications | Enterprise integrations | Flexible frontend queries | Microservices |

### Which would you choose for your projects?

| Requirement | Suitable starting point |
|---|---|
| LegalOS frontend and backend | REST |
| Contract management CRUD | REST |
| Flexible nested dashboard queries | REST or GraphQL |
| Internal high-throughput microservices | REST or gRPC |
| Real-time LLM token delivery | SSE |
| Collaborative document editing | WebSockets |
| Legacy enterprise integration | SOAP where required |

---

# Part D: API Request and Response Design

## 27.14 Path parameters vs query parameters vs request body

Consider:

```http
GET /api/courts/101/judgments?year=2025&limit=100
```

| Parameter | Type |
|---|---|
| `101` | Path parameter |
| `year=2025` | Query parameter |
| `limit=100` | Query parameter |

### Path parameters

Identify particular resources.

```http
GET /api/documents/501
```

### Query parameters

Commonly used for filtering, sorting and pagination.

```http
GET /api/documents?court=SC&year=2025
```

### Request body

Commonly used to submit structured information.

```http
POST /api/interact
```

```json
{
  "document_ids": ["DOC101", "DOC102"],
  "question": "Compare the termination clauses",
  "answer_style": "tabular"
}
```

### Headers

Used for metadata such as authentication and content type.

```http
Authorization: Bearer <token>
Content-Type: application/json
Accept: application/json
```

Avoid placing sensitive access credentials in query parameters because URLs may be recorded in logs and other systems.

---

## 27.15 Important API status codes

| Status | Meaning | Example |
|---:|---|---|
| 200 | OK | Resource retrieved |
| 201 | Created | Contract created |
| 202 | Accepted | Background analysis job accepted |
| 204 | No Content | Successful deletion |
| 304 | Not Modified | Cached resource remains valid |
| 400 | Bad Request | Malformed request |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Operation not permitted |
| 404 | Not Found | Resource unavailable |
| 409 | Conflict | Duplicate or incompatible operation |
| 422 | Unprocessable Content | Semantically invalid request |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Unexpected backend failure |
| 502 | Bad Gateway | Invalid upstream response |
| 503 | Service Unavailable | Temporary service unavailability |
| 504 | Gateway Timeout | Upstream service timed out |

### Important distinction: 200 vs 202

Suppose a user submits 500 documents for AI analysis.

```http
POST /api/analysis/jobs
```

The backend accepts the request and queues the job.

```http
202 Accepted
```

```json
{
  "job_id": "JOB101",
  "status": "queued"
}
```

The response means the request has been accepted, not that analysis is already complete.

The user can subsequently retrieve the job status or subscribe to progress updates.

This is directly applicable to your Claude batch processing implementation.

---

## 27.16 Designing consistent error responses

Avoid returning unclear errors such as:

```json
{
  "error": "Something went wrong"
}
```

A more useful response could be:

```json
{
  "code": "DOCUMENT_NOT_FOUND",
  "message": "The requested document is unavailable.",
  "request_id": "REQ501"
}
```

For validation errors, include appropriate field-level information.

```json
{
  "code": "VALIDATION_ERROR",
  "errors": [
    {
      "field": "document_ids",
      "message": "At least one document is required."
    }
  ]
}
```

Do not expose database passwords, access tokens, internal stack traces or other sensitive implementation details in public error responses.

# Part E: API Authentication and Authorization

## 27.17 Authentication vs authorization

This is one of the most frequently asked backend development interview questions.

| Authentication | Authorization |
|---|---|
| Who are you? | What are you allowed to do? |
| Verifies identity | Verifies permissions |
| Login, OTP, passwords | Roles, access rights, policies |
| Generally occurs first | Occurs after identity is established |

### Example from LegalOS

A user logs into the application using their credentials.

```text
User Login
     ↓
Authentication Successful
     ↓
User Requests Private Document
     ↓
Authorization Check
     ↓
Access Granted or Denied
```

A successfully authenticated user must not automatically receive access to every document in an organization.

---

## 27.18 What is an API key?

An API key is a credential used to identify or authorize an application accessing an API.

```python
import os
import requests

headers = {
    "Authorization": (
        f"Bearer {os.environ['API_KEY']}"
    )
}

response = requests.get(
    "https://api.example.com/documents",
    headers=headers,
    timeout=30
)
```

Different providers may expect different authentication headers.

For example, some providers use:

```http
Authorization: Bearer <api-key>
```

Others use:

```http
x-api-key: <api-key>
```

### API key security

Store API keys in environment variables or secret management services such as AWS Secrets Manager.

Never hardcode production API keys, expose them in frontend code, commit them to GitHub or include them in application logs.

---

## 27.19 What is Basic Authentication?

Basic Authentication sends credentials using a Base64-encoded username and password.

```python
response = requests.get(
    url,
    auth=("username", "password"),
    timeout=30
)
```

Base64 is encoding, not encryption.

Basic Authentication must be protected using HTTPS when transmitting credentials.

---

## 27.20 What is JWT?

JWT stands for **JSON Web Token**.

It is a compact token format frequently used to transmit identity and authorization claims.

A typical signed JWT consists of three parts:

```text
HEADER.PAYLOAD.SIGNATURE
```

### Header

Describes the token type and signing algorithm.

```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

### Payload

Contains claims.

```json
{
  "sub": "USER101",
  "role": "admin",
  "organization_id": "ORG501",
  "exp": 1800000000
}
```

### Signature

Allows the recipient to verify token authenticity and detect unauthorized modifications.

### Important interview question

**Is a JWT encrypted?**

Not necessarily.

An ordinary signed JWT contains an encoded payload that can be decoded without possessing the signing key.

The signature protects integrity and authenticity, not confidentiality.

Do not put passwords or unnecessary confidential information inside JWT payloads.

---

## 27.21 How does JWT authentication work?

```text
User Submits Credentials
          ↓
Backend Verifies Identity
          ↓
Backend Issues Access Token
          ↓
Frontend Sends Token with Request
          ↓
Backend Validates Token
          ↓
Backend Checks Permissions
          ↓
Protected Resource Returned
```

Example request:

```http
GET /api/documents
Authorization: Bearer <access-token>
```

The backend should validate the token's signature, expiration, issuer, audience and other applicable claims.

It should also check whether the requested operation is permitted.

---

## 27.22 Access token vs refresh token

| Access token | Refresh token |
|---|---|
| Used to access protected APIs | Used to obtain new access tokens |
| Usually short-lived | Usually longer-lived |
| Sent to relevant resource servers | Sent to the appropriate token endpoint |
| Frequently used | Used when renewal is required |
| Should contain limited permissions | Requires strong storage protection |

### Authentication flow

```text
Login
  ↓
Access Token + Refresh Token
  ↓
Access Protected APIs
  ↓
Access Token Expires
  ↓
Refresh Token Exchange
  ↓
New Access Token
```

Refresh-token rotation and revocation mechanisms can help reduce the risks associated with stolen credentials.

---

## 27.23 Session authentication vs JWT authentication

| Session authentication | JWT authentication |
|---|---|
| Session state is commonly stored server-side | Token may contain independently verifiable claims |
| Client holds session identifier | Client holds token |
| Server retrieves session information | Server validates token |
| Revocation can be straightforward | Immediate revocation may require additional mechanisms |
| Common in traditional web applications | Common in distributed API systems |

JWT authentication is not automatically more secure or scalable.

The appropriate choice depends on application architecture, revocation requirements, token lifetime and security controls.

---

## 27.24 What is OAuth 2.0?

OAuth 2.0 is an authorization framework that allows applications to obtain limited access to protected resources.

### Layman's example

Suppose LegalOS wants to import documents from a user's Google Drive.

Instead of asking the user for their Google password:

```text
LegalOS Requests Permission
          ↓
User Opens Google Authorization Page
          ↓
User Grants Selected Permissions
          ↓
Google Issues Authorization Code
          ↓
LegalOS Exchanges Code for Token
          ↓
LegalOS Accesses Permitted Files
```

The user can grant limited access without sharing their account password with LegalOS.

### Important OAuth terminology

| Term | Meaning |
|---|---|
| Resource owner | Entity granting access to protected resources |
| Client | Application requesting access |
| Authorization server | Issues authorization tokens |
| Resource server | Hosts protected resources |
| Scope | Requested or granted permission |
| Authorization code | Temporary code exchanged for tokens |
| Access token | Credential for accessing protected resources |
| Redirect URI | Registered destination for authorization responses |

---

## 27.25 OAuth grant types

| Grant type | Typical purpose |
|---|---|
| Authorization Code with PKCE | User-facing applications |
| Client Credentials | Machine-to-machine communication |
| Refresh Token | Renew access tokens |
| Device Authorization | Devices with limited input capabilities |
| Implicit | Older approach, generally discouraged |
| Resource Owner Password Credentials | Legacy approach that should not be used in new designs |

For modern OAuth integrations, Authorization Code with PKCE is an important security mechanism. Current OAuth security guidance also discourages insecure legacy flows. [RFC Editor](https://www.rfc-editor.org/rfc/rfc9700.html?utm_source=chatgpt.com)

---

## 27.26 What is PKCE?

PKCE stands for **Proof Key for Code Exchange**.

It helps protect authorization-code flows against interception and misuse of authorization codes.

```text
Application Generates Code Verifier
                 ↓
Derives Code Challenge
                 ↓
Sends Challenge with Authorization Request
                 ↓
Receives Authorization Code
                 ↓
Exchanges Code + Original Verifier
                 ↓
Authorization Server Verifies Proof
                 ↓
Issues Tokens
```

You should understand this concept when integrating Google Drive, Microsoft services or enterprise authentication providers.

---

## 27.27 What is OpenID Connect?

OpenID Connect, or OIDC, is an identity layer built on top of OAuth 2.0.

| OAuth 2.0 | OpenID Connect |
|---|---|
| Delegated authorization | Authentication and identity |
| Allows resource access | Helps establish user identity |
| Uses access tokens | Introduces ID tokens |
| Example: Access Google Drive | Example: Sign in with Google |

### JWT vs OAuth vs OIDC

| Concept | What it actually is |
|---|---|
| JWT | Token format |
| OAuth 2.0 | Authorization framework |
| OpenID Connect | Identity protocol built on OAuth |
| API key | Application credential |
| SSO | Single sign-on capability |

These terms are often incorrectly used interchangeably.

---

## 27.28 RBAC vs ABAC

### RBAC — Role-Based Access Control

Permissions depend on assigned roles.

| Role | Permissions |
|---|---|
| Organization Owner | Manage organization |
| Admin | Manage permitted resources and users |
| Reviewer | Review assigned contracts |
| Viewer | Read permitted resources |

### ABAC — Attribute-Based Access Control

Permissions depend on attributes and contextual policies.

Example:

```python
allowed = (
    user.organization_id
    == document.organization_id

    and document.classification
    in user.allowed_classifications
)
```

### Comparison

| RBAC | ABAC |
|---|---|
| Role-based decisions | Attribute-based decisions |
| Easier to understand | More flexible policies |
| Suitable for common permission structures | Suitable for fine-grained access |
| Example: Admin role | Example: Same team, region and document classification |

For your legal technology platform, organization roles alone may not be sufficient. You may also need document-level, private-space, matter-level and team-level access restrictions.

---

# Part F: FastAPI Development

## 27.29 What is FastAPI?

FastAPI is a Python framework for developing APIs using Python type annotations and ASGI-based execution.

Important capabilities include request validation, dependency injection, asynchronous endpoints, OpenAPI documentation and streaming responses. [FastAPI](https://fastapi.tiangolo.com/?utm_source=chatgpt.com)

### Installation

```bash
pip install fastapi uvicorn
```

### Basic application

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "API is running"
    }
```

Run the application:

```bash
uvicorn main:app --reload
```

Development endpoints:

| Endpoint | Purpose |
|---|---|
| `/` | Application endpoint |
| `/docs` | Interactive Swagger UI |
| `/redoc` | Alternative API documentation |
| `/openapi.json` | OpenAPI schema |

Use `--reload` for development rather than ordinary production execution.

---

## 27.30 Path and query parameters

```python
from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/documents/{document_id}")
def get_document(
    document_id: int,
    include_text: bool = False
):

    return {
        "document_id": document_id,
        "include_text": include_text
    }
```

Request:

```http
GET /documents/101?include_text=true
```

Response:

```json
{
  "document_id": 101,
  "include_text": true
}
```

### Validating query parameters

```python
@app.get("/documents")
def list_documents(

    limit: int = Query(
        default=20,
        ge=1,
        le=100
    ),

    offset: int = Query(
        default=0,
        ge=0
    )
):

    return {
        "limit": limit,
        "offset": offset
    }
```

The framework validates the supplied parameter values.

---

## 27.31 Pydantic request models

Suppose you are developing an AI document analysis endpoint.

```python
from typing import Literal

from pydantic import BaseModel, Field


class AnalysisRequest(BaseModel):

    document_ids: list[str] = Field(
        min_length=1,
        max_length=100
    )

    question: str = Field(
        min_length=1,
        max_length=10000
    )

    answer_style: Literal[
        "narrative",
        "tabular"
    ]

    overall_mode: Literal[
        "each",
        "overall"
    ]
```

Endpoint:

```python
@app.post("/analyze")
async def analyze(
    request: AnalysisRequest
):

    return {
        "document_count": len(
            request.document_ids
        ),

        "answer_style": request.answer_style,

        "status": "accepted"
    }
```

This is similar to the type of input validation required by your Interact API.

---

## 27.32 Response models

Response models define the expected outgoing data structure.

```python
from pydantic import BaseModel


class AnalysisResponse(BaseModel):

    session_id: str

    status: str

    document_count: int
```

```python
@app.post(
    "/analysis",
    response_model=AnalysisResponse
)
def create_analysis(
    request: AnalysisRequest
):

    return {

        "session_id": "SESSION101",

        "status": "accepted",

        "document_count": len(
            request.document_ids
        )
    }
```

Response models provide a predictable interface and help prevent unintended internal fields from appearing in API responses.

---

## 27.33 Exception handling

```python
from fastapi import HTTPException


@app.get("/documents/{document_id}")
def get_document(document_id: int):

    document = find_document(document_id)

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document
```

Here, `find_document()` represents your actual database lookup.

A production implementation should also verify that the authenticated user has access to the document.

---

## 27.34 What is dependency injection?

Dependency injection allows an endpoint to declare required services or resources rather than constructing them directly.

Examples include database sessions, authentication services, organization context and permission checks.

```python
from fastapi import Depends


def get_database():

    database = create_database_session()

    try:

        yield database

    finally:

        database.close()
```

```python
@app.get("/documents")
def get_documents(
    database=Depends(get_database)
):

    return fetch_documents(database)
```

FastAPI manages the execution of declared dependencies and makes their results available to the endpoint. [FastAPI](https://fastapi.tiangolo.com/tutorial/dependencies/?utm_source=chatgpt.com)

### Advantages

Dependency injection improves reusability, testing, resource management and separation of responsibilities.

---

## 27.35 Authentication using dependencies

```python
from fastapi import Depends
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

security = HTTPBearer()


def get_current_user(

    credentials:
        HTTPAuthorizationCredentials

    = Depends(security)
):

    token = credentials.credentials

    return verify_access_token(token)
```

Protected endpoint:

```python
@app.get("/profile")
def profile(
    user=Depends(get_current_user)
):

    return {
        "user_id": user.id
    }
```

`verify_access_token()` must implement or delegate actual token verification.

Simply extracting a bearer token does not authenticate the user. [cheatsheetseries.owasp.org](https://cheatsheetseries.owasp.org/cheatsheets/FastAPI_Security_Cheat_Sheet.html?utm_source=chatgpt.com)

---

## 27.36 FastAPI `def` vs `async def`

| `def` | `async def` |
|---|---|
| Synchronous endpoint | Asynchronous endpoint |
| Typically executed through a thread pool by FastAPI | Executed through the event loop |
| Suitable for blocking libraries | Suitable for asynchronous I/O libraries |
| Can use Requests | Can use HTTPX AsyncClient or AsyncAnthropic |

Example:

```python
@app.get("/external-data")
async def get_external_data():

    async with httpx.AsyncClient() as client:

        response = await client.get(
            "https://api.example.com/data"
        )

        response.raise_for_status()

        return response.json()
```

In production, reuse appropriately configured HTTP clients rather than creating one for every incoming request.

---

# Part G: Django REST Framework

## 27.37 What is Django REST Framework?

Django REST Framework, commonly called DRF, is a toolkit for building APIs using Django.

It provides serializers, authentication, permissions, views, viewsets, routers and pagination.

### Installation

```bash
pip install djangorestframework
```

### Basic serializer

```python
from rest_framework import serializers

from .models import Document


class DocumentSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Document

        fields = [
            "id",
            "name",
            "created_at"
        ]
```

A serializer converts model objects into API-friendly representations and validates incoming data.

---

## 27.38 APIView

```python
from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework.permissions import (
    IsAuthenticated
)


class DocumentListView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        documents = Document.objects.filter(
            created_by=request.user
        )

        serializer = DocumentSerializer(
            documents,
            many=True
        )

        return Response(
            serializer.data
        )
```

This example scopes documents to their creator.

An actual team-based or organization-based system would implement its complete access policy rather than relying exclusively on `created_by`.

---

## 27.39 APIView vs GenericAPIView vs ViewSet

| Component | Purpose |
|---|---|
| APIView | Explicit endpoint implementation |
| GenericAPIView | Reusable model-oriented API behavior |
| ViewSet | Groups related resource operations |
| ModelViewSet | Provides standard model CRUD operations |
| Router | Generates URL routes for viewsets |

Example:

```python
from rest_framework.viewsets import (
    ModelViewSet
)


class DocumentViewSet(ModelViewSet):

    serializer_class = DocumentSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        return Document.objects.filter(
            created_by=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )
```

This provides a more concise resource-oriented CRUD implementation.

---

## 27.40 Django REST Framework vs FastAPI

| Feature | Django REST Framework | FastAPI |
|---|---|---|
| Framework ecosystem | Django | ASGI ecosystem |
| ORM | Django ORM | ORM selected by developer |
| Admin panel | Django admin available | Not built in |
| Request validation | DRF serializers | Pydantic |
| Authentication | Django and DRF mechanisms | Dependencies and selected libraries |
| CRUD development | Highly convenient | Flexible |
| Async-oriented API workloads | Requires appropriate stack and implementation | Designed with ASGI and async support |
| Typical usage | Business applications | Microservices and AI inference APIs |

### Why use both?

Your existing architecture is a good example:

```text
DJANGO
│
├── User management
├── Organizations and teams
├── Permissions
├── Billing
├── Document management
└── Application database

           ↓

FASTAPI
│
├── LLM requests
├── RAG retrieval
├── Document analysis
├── Async streaming
└── Batch inference coordination
```

### Interview-ready answer

> I would use Django REST Framework for business-oriented functionality requiring user management, ORM integration, permissions and administrative capabilities. FastAPI is particularly useful for asynchronous AI microservices, model integration and streaming responses. Both can coexist in a service-oriented architecture.

---

# Part H: ASGI, WSGI and Middleware

## 27.41 What is WSGI?

WSGI stands for **Web Server Gateway Interface**.

It defines a standard interface between Python web applications and compatible web servers.

Traditional synchronous Django deployments commonly use WSGI.

```text
HTTP Request
     ↓
WSGI Server
     ↓
Django Application
     ↓
HTTP Response
```

---

## 27.42 What is ASGI?

ASGI stands for **Asynchronous Server Gateway Interface**.

It supports asynchronous communication patterns and different protocol types, including HTTP and WebSockets.

```text
HTTP / WebSocket Request
          ↓
      ASGI Server
          ↓
 Asynchronous Application
```

| WSGI | ASGI |
|---|---|
| Primarily synchronous interface | Asynchronous-capable interface |
| Traditional HTTP request-response | HTTP and WebSocket support |
| Common traditional Python deployment | Common modern async deployment |
| Example: Gunicorn WSGI workers | Example: Uvicorn or Daphne |

Django supports both WSGI and ASGI deployment.

---

## 27.43 What is middleware?

Middleware intercepts requests and responses to perform shared operations.

```text
Client Request
      ↓
Authentication Middleware
      ↓
Logging Middleware
      ↓
Application Endpoint
      ↓
Response Processing
      ↓
Client Response
```

Typical responsibilities include:

| Middleware | Purpose |
|---|---|
| Logging | Record request information |
| Authentication | Establish request identity |
| CORS | Apply cross-origin browser policies |
| Request tracing | Attach correlation identifiers |
| Compression | Reduce suitable response sizes |
| Security headers | Apply response security policies |
| Error handling | Standardize unexpected errors |

### FastAPI middleware example

```python
import time
import uuid


@app.middleware("http")
async def request_tracking(
    request,
    call_next
):

    request_id = str(uuid.uuid4())

    start = time.perf_counter()

    response = await call_next(request)

    duration = (
        time.perf_counter() - start
    )

    response.headers[
        "X-Request-ID"
    ] = request_id

    response.headers[
        "X-Process-Time"
    ] = str(duration)

    return response
```

For streaming responses, this simple timer does not necessarily measure the entire stream lifetime. You should separately measure time to first token and total streaming duration.

---

## 27.44 Middleware vs dependency injection

| Middleware | Dependency |
|---|---|
| Applies broadly across request processing | Applies to endpoints declaring the dependency |
| Useful for request-wide concerns | Useful for endpoint-specific resources |
| Request logging and tracing | Database sessions and permission checks |
| Usually wraps the application | Usually executes as part of endpoint preparation |

Both mechanisms can participate in authentication and authorization, depending on framework design.

---

# Part I: CORS and Browser Security

## 27.45 What is CORS?

CORS stands for **Cross-Origin Resource Sharing**.

Suppose your frontend runs at:

```text
https://frontend.example.com
```

Your backend runs at:

```text
https://api.example.com
```

These represent different origins.

Browsers apply same-origin security policies. CORS headers allow servers to specify which other origins may read appropriate responses through browser scripts. [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS?utm_source=chatgpt.com)

---

## 27.46 Configure CORS in FastAPI

```python
from fastapi.middleware.cors import (
    CORSMiddleware
)

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000",
        "https://frontend.example.com"
    ],

    allow_credentials=True,

    allow_methods=[
        "GET",
        "POST",
        "PATCH",
        "DELETE"
    ],

    allow_headers=[
        "Authorization",
        "Content-Type"
    ]
)
```

Use explicit trusted origins for authenticated production applications.

---

## 27.47 What is a preflight request?

For certain cross-origin requests, the browser first sends an `OPTIONS` request.

```text
Browser
   ↓
OPTIONS Request
   ↓
Server Returns CORS Policy
   ↓
Browser Evaluates Policy
   ↓
Actual Request
```

### Important interview question

**Is CORS an authentication mechanism?**

No.

CORS governs certain browser cross-origin interactions. It does not prevent arbitrary non-browser clients from calling your API.

You still need backend authentication, authorization, validation and appropriate CSRF protection.

---

# Part J: Third-Party API Integration

## 27.48 How should you integrate an external API?

A reliable third-party integration should isolate external service behavior behind a dedicated client or service layer.

```text
Application Endpoint
         ↓
Business Service
         ↓
External API Client
         ↓
Third-Party Provider
         ↓
Response Validation
         ↓
Business Logic
```

For example, rather than invoking Claude independently throughout your application, you can maintain a reusable model integration layer.

---

## 27.49 Build a reusable asynchronous API client

```python
import httpx


class ExternalAPIClient:

    def __init__(
        self,
        base_url,
        api_key
    ):

        self.client = httpx.AsyncClient(

            base_url=base_url,

            headers={
                "Authorization":
                    f"Bearer {api_key}"
            },

            timeout=httpx.Timeout(
                30.0,
                connect=5.0
            )
        )

    async def get(self, endpoint, params=None):

        response = await self.client.get(
            endpoint,
            params=params
        )

        response.raise_for_status()

        return response.json()

    async def post(self, endpoint, data):

        response = await self.client.post(
            endpoint,
            json=data
        )

        response.raise_for_status()

        return response.json()

    async def close(self):

        await self.client.aclose()
```

### Advantages

This centralizes authentication headers, timeout policies, connection reuse, error handling and response processing.

The caller must manage the client's lifecycle. Retry policies and schema validation would be additional production features.

---

## 27.50 What is timeout configuration?

External API operations can wait for several different resources.

| Timeout | Purpose |
|---|---|
| Connect timeout | Limit waiting to establish a connection |
| Read timeout | Limit waiting for incoming data |
| Write timeout | Limit waiting to send outgoing data |
| Pool timeout | Limit waiting for a pooled connection |
| Overall deadline | Limit the complete logical operation |

Example:

```python
timeout = httpx.Timeout(

    connect=5.0,

    read=60.0,

    write=30.0,

    pool=10.0
)
```

For LLM streaming, the appropriate read timeout depends on expected gaps between incoming events.

A read timeout is not necessarily an overall request deadline.

---

## 27.51 How should you handle API errors?

| Error | Recommended handling |
|---|---|
| HTTP 400 | Correct request |
| HTTP 401 | Check or renew authorized credentials |
| HTTP 403 | Investigate permission issue |
| HTTP 404 | Verify resource identity |
| HTTP 429 | Respect rate limits and retry instructions |
| HTTP 500 | Consider bounded retry |
| HTTP 503 | Backoff and retry where appropriate |
| Network timeout | Retry only if the operation is safe to repeat |
| Invalid JSON | Validate upstream response |
| Schema mismatch | Reject or quarantine response |

For an LLM API, automatically retrying a failed request can sometimes duplicate inference work and expenditure.

This makes retry design particularly important in AI applications.

---

## 27.52 What is a circuit breaker?

A circuit breaker prevents an application from repeatedly calling an unhealthy external service.

### Three states

```text
CLOSED
  ↓
Repeated Failures
  ↓
OPEN
  ↓
Recovery Period
  ↓
HALF-OPEN
  │
  ├── Successful Probe → CLOSED
  │
  └── Failed Probe → OPEN
```

| State | Behaviour |
|---|---|
| Closed | Requests proceed normally |
| Open | Requests fail fast or use an approved fallback |
| Half-open | Limited requests test whether the service has recovered |

### Example

Your Claude integration receives repeated service-unavailable responses.

Without a circuit breaker, every incoming user request may trigger another failing operation.

With a circuit breaker, the application temporarily stops sending ordinary requests to the unhealthy provider and can communicate service unavailability or use an appropriate fallback.

### Retry vs circuit breaker

| Retry | Circuit breaker |
|---|---|
| Attempts recovery of an individual operation | Protects the application from persistent dependency failures |
| Repeats selected operations | Temporarily stops ordinary operations |
| Useful for transient errors | Useful for sustained outages |

---

## 27.53 What is the bulkhead pattern?

The bulkhead pattern isolates resources so that failure or excessive demand in one component does not overwhelm the entire system.

For example:

```text
Interactive LLM Requests
        ↓
Dedicated Worker Pool A


Bulk Document Processing
        ↓
Dedicated Worker Pool B


Embedding Requests
        ↓
Dedicated Worker Pool C
```

If bulk document processing consumes all its allocated capacity, interactive users still retain their reserved execution capacity.

This pattern is relevant to your narrative, tabular and batch Interact workloads.

---

# Part K: Webhooks and Polling

## 27.54 What is polling?

Polling means repeatedly requesting information from an external service to check whether its state has changed.

Suppose you submit an asynchronous LLM batch.

```text
Submit Batch
     ↓
Receive Batch ID
     ↓
Check Status
     ↓
Still Processing
     ↓
Check Again Later
     ↓
Completed
     ↓
Retrieve Results
```

Example:

```python
import asyncio


async def poll_batch(
    client,
    batch_id
):

    async with asyncio.timeout(1800):

        while True:

            result = await client.get(
                f"/batches/{batch_id}"
            )

            if result["status"] in {
                "completed",
                "failed",
                "cancelled"
            }:

                return result

            await asyncio.sleep(30)
```

The endpoint and status values are illustrative. Actual providers use their own batch interfaces and status contracts.

For long-running durable operations, scheduled status checks with persisted job state are generally preferable to keeping an individual application task alive indefinitely.

---

## 27.55 What is a webhook?

A webhook allows an external service to notify your application when an event occurs.

Instead of your application repeatedly asking:

```text
Has the payment completed?
Has the payment completed?
Has the payment completed?
```

The payment provider sends an event when the payment completes.

```text
Payment Provider
       ↓
Payment Completed
       ↓
POST /webhooks/payment
       ↓
Your Backend
       ↓
Validate Event
       ↓
Update Subscription
```

### Example webhook payload

```json
{
  "event_id": "EVT101",
  "event_type": "payment.completed",
  "payment_id": "PAY501",
  "amount": 5000
}
```

The actual payload depends on the provider's documentation.

---

## 27.56 Polling vs webhook

| Polling | Webhook |
|---|---|
| Client repeatedly checks status | Provider pushes an event |
| Creates recurring requests | Usually fewer unnecessary requests |
| Detection latency depends on interval | Potentially near-real-time notification |
| Easy when status API exists | Requires provider webhook support |
| No public callback necessarily required | Requires a reachable authorized endpoint |
| Example: Batch-status polling | Example: Payment completion event |

### Which should you choose?

If the provider supports reliable signed webhooks, event-driven integration can be more efficient.

If it only provides status retrieval, polling is appropriate.

A periodic reconciliation job can also help recover missed webhook events.

---

## 27.57 Webhook signature verification

A public webhook endpoint should not trust every incoming request.

Otherwise, an unauthorized request could attempt to trigger a payment or subscription update.

A typical provider may sign webhook content using a shared secret.

### Educational HMAC example

```python
import hmac
import hashlib


def verify_signature(
    payload,
    received_signature,
    secret
):

    expected = hmac.new(

        secret.encode("utf-8"),

        payload,

        hashlib.sha256

    ).hexdigest()

    return hmac.compare_digest(
        expected,
        received_signature
    )
```

Production implementations must follow the provider's exact signature format, timestamp rules, secret rotation mechanism and replay-protection requirements.

For payment providers, prefer their official webhook-verification SDKs where available.

---

## 27.58 Webhook idempotency

A provider might deliver the same event more than once.

```text
Webhook EVT101 → Delivered

Webhook EVT101 → Delivered Again
```

Without idempotency, the subscription might be updated or credited twice.

A suitable database constraint:

```sql
CREATE TABLE processed_webhook_events (

    provider TEXT NOT NULL,

    event_id TEXT NOT NULL,

    processed_at TIMESTAMPTZ NOT NULL
        DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (
        provider,
        event_id
    )
);
```

The event-processing marker and corresponding business change should be persisted atomically where possible.

This is particularly relevant to billing integrations involving payment confirmation, subscription activation and quota allocation.

---

# Part L: REST vs WebSockets vs SSE

This is especially important for your interview because you already work with streaming AI responses.

## 27.59 Traditional HTTP request-response

```text
Client ─── Request ───→ Server

Client ←── Response ─── Server
```

Suitable for retrieving documents, creating contracts, updating user details and fetching dashboard data.

However, repeatedly polling to obtain small real-time updates may be inefficient.

---

## 27.60 What is SSE?

SSE stands for **Server-Sent Events**.

It allows a server to send a sequence of events to a client over an HTTP connection.

```text
Client ───── Connect ─────→ Server

Client ←──── Event 1 ───── Server

Client ←──── Event 2 ───── Server

Client ←──── Event 3 ───── Server
```

Communication is primarily server-to-client over that event stream.

### Example LLM events

```text
data: {"text":"The"}

data: {"text":" agreement"}

data: {"text":" expires"}

data: {"text":" next month."}
```

SSE uses the `text/event-stream` media type.

---

## 27.61 Implement SSE using FastAPI

```python
import asyncio
import json

from fastapi.responses import (
    StreamingResponse
)


async def generate_events():

    tokens = [
        "Revenue",
        " declined",
        " by",
        " 30%."
    ]

    for token in tokens:

        payload = json.dumps({
            "text": token
        })

        yield f"data: {payload}\n\n"

        await asyncio.sleep(0.2)

    yield (
        "event: completed\n"
        "data: {}\n\n"
    )


@app.get("/stream")
async def stream():

    return StreamingResponse(

        generate_events(),

        media_type="text/event-stream"
    )
```

This example demonstrates SSE framing using simulated tokens rather than a real LLM request.

---

## 27.62 What are SSE event IDs?

SSE events can contain fields such as:

```text
id: 101
event: progress
data: {"completed":25,"total":100}

```

| Field | Purpose |
|---|---|
| `id` | Event identifier |
| `event` | Event type |
| `data` | Event payload |
| `retry` | Suggested reconnection delay in milliseconds |

Event identifiers can support resuming an interrupted stream if the server maintains a replayable event history.

This is useful for restoring long-running AI sessions after a user refreshes the browser.

---

## 27.63 SSE vs HTTP streaming

Not every streaming HTTP response is SSE.

| HTTP streaming | SSE |
|---|---|
| Sends a response incrementally | Sends events using a defined text format |
| Can transmit various formats | Uses `text/event-stream` |
| May send raw text or JSONL | Supports named events and event IDs |
| General response mechanism | Specific server-to-client event protocol |

Your FastAPI `StreamingResponse` can deliver SSE, but the actual yielded content must follow SSE formatting to behave as an SSE stream.

---

## 27.64 What are WebSockets?

WebSockets provide a persistent bidirectional communication channel.

```text
Client ←──────────────→ Server

Both sides can send messages
over the established connection.
```

Typical use cases include live chat, collaborative document editing, interactive notifications and real-time multiplayer applications.

### FastAPI example

```python
from fastapi import WebSocket


@app.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket
):

    await websocket.accept()

    try:

        while True:

            message = await websocket.receive_text()

            await websocket.send_json({
                "received": message
            })

    finally:

        # Perform connection cleanup.
        pass
```

This is a minimal echo example. Production WebSocket endpoints require authentication, connection cleanup, disconnect handling and message validation.

---

## 27.65 REST vs SSE vs WebSockets

| Feature | REST-style HTTP | SSE | WebSockets |
|---|---|---|---|
| Communication | Request-response | Server-to-client events | Bidirectional |
| Connection | Request-oriented | Long-lived HTTP response | Persistent upgraded connection |
| Reconnection | Client-managed | Native EventSource can reconnect | Application-managed |
| Binary support | Yes | Text-based events | Yes |
| Best use | CRUD and ordinary queries | LLM tokens and progress updates | Interactive collaboration |

### Practical selection for your applications

| Feature | Recommended mechanism |
|---|---|
| Create contract | REST |
| Fetch case details | REST |
| Stream Claude output | SSE or another HTTP streaming format |
| Document processing progress | SSE |
| Batch completion notifications | SSE or WebSockets |
| Collaborative OnlyOffice editing | WebSocket-based integration where supported |
| Stop LLM generation | REST cancellation endpoint |
| Payment notification | Webhook |

---

## 27.66 Can SSE be used with POST requests?

Yes, a server can return an SSE-formatted streaming response to a POST request.

However, the browser's native `EventSource` interface does not allow specifying a POST request body.

For an LLM endpoint receiving a user question and document IDs, you could use JavaScript `fetch()` and consume the response stream.

Alternatively:

```text
POST /analysis/jobs
        ↓
Receive Session ID
        ↓
GET /analysis/jobs/{session_id}/events
        ↓
Subscribe using EventSource
```

Both designs are possible.

The second separates job creation from event delivery, which can simplify reconnection and session recovery.

---

## 27.67 Streaming architecture using Redis Streams

Your existing technology stack can support a design like this:

```text
Frontend
    ↓
Django / FastAPI
    ↓
Create Analysis Session
    ↓
LLM Processing Worker
    ↓
Redis Stream
    ↓
SSE Endpoint
    ↓
Frontend Receives Events
```

Example event:

```json
{
  "session_id": "SESSION101",
  "sequence": 15,
  "event_type": "text_delta",
  "data": {
    "text": "The agreement..."
  }
}
```

### Why introduce Redis Streams?

It can decouple model execution from frontend connections, support distributed event delivery and provide replayable events when retention and persistence are configured appropriately.

If the frontend disconnects, processing may continue according to the application's policy.

On reconnection, the frontend can request events after its last received event identifier.

---

# Part M: API Pagination, Filtering and Versioning

## 27.68 API pagination

Suppose your judicial database contains five million judgments.

Returning all records in one API response would create excessive database, network and client memory usage.

Use pagination instead.

```http
GET /api/judgments?limit=100&offset=0
```

Response:

```json
{
  "count": 5000000,
  "next_offset": 100,
  "results": []
}
```

The empty results array is a shortened representation for demonstration.

### Pagination approaches

| Approach | Example |
|---|---|
| Page-based | `?page=2` |
| Offset-based | `?offset=100&limit=50` |
| Cursor-based | `?cursor=abc123` |
| Keyset-based | `?after_id=101` |

Cursor or keyset pagination is often advantageous for large, consistently ordered datasets.

---

## 27.69 Filtering and sorting

```http
GET /api/contracts?status=executed&year=2026&sort=-created_at
```

The backend should validate supported filter and sort fields.

Do not directly insert arbitrary user-provided column names or expressions into SQL queries.

---

## 27.70 What is API versioning?

API versioning allows the interface to evolve without immediately breaking existing clients.

```http
/api/v1/documents
/api/v2/documents
```

### Common strategies

| Strategy | Example |
|---|---|
| URL versioning | `/api/v2/documents` |
| Header versioning | `API-Version: 2` |
| Media-type versioning | Versioned Accept media type |

### Backward compatibility

Adding an optional response field is often backward-compatible.

Renaming required fields, changing data types or changing the meaning of an existing field can break clients.

For your document-processing microservices, versioning is useful when changing extraction schemas, citation formats or streaming event structures.

---

## 27.71 What are idempotency keys?

Idempotency keys allow a server to recognize repeated requests representing the same logical operation.

```http
POST /api/analysis/jobs
Idempotency-Key: 8a37f501-unique-key
```

If the client retries with the same key and equivalent payload, a correctly implemented server can return the previously created job rather than starting a duplicate operation.

This requires explicit server-side support; simply supplying the header does not guarantee idempotency. [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key?utm_source=chatgpt.com)

### Suggested storage

```sql
CREATE TABLE idempotency_records (

    user_id UUID NOT NULL,

    endpoint TEXT NOT NULL,

    idempotency_key TEXT NOT NULL,

    request_hash TEXT NOT NULL,

    response_data JSONB,

    created_at TIMESTAMPTZ NOT NULL
        DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (
        user_id,
        endpoint,
        idempotency_key
    )
);
```

If the same key is reused with a different request payload, the application should reject the conflict according to its API contract.

---

# Part N: API Gateway and Microservice Architecture

## 27.72 What is an API Gateway?

An API Gateway provides a centralized entry point for accessing backend services.

```text
                     FRONTEND
                         ↓
                    API GATEWAY
                         │
       ┌─────────────────┼─────────────────┐
       ↓                 ↓                 ↓
 User Service      AI Service       Billing Service
       ↓                 ↓                 ↓
 PostgreSQL          LLM APIs         Payments
```

An API Gateway may provide routing, authentication integration, rate limiting, request logging, TLS termination and response handling.

It does not eliminate the need for service-level authorization and business validation.

---

## 27.73 API Gateway vs load balancer vs reverse proxy

| API Gateway | Load balancer | Reverse proxy |
|---|---|---|
| API access management | Distributes traffic | Forwards requests |
| Can enforce API policies | Supports workload availability | Hides backend network structure |
| Request-level routing | Routes to available instances | Can terminate TLS and route requests |
| Rate limits and API credentials | Health checks and balancing | Headers, caching and compression |

These responsibilities can overlap depending on the technology.

---

## 27.74 What is service-to-service authentication?

Suppose Django calls your internal FastAPI AI service.

```text
Frontend
   ↓
Django
   ↓
FastAPI
   ↓
Claude / Bedrock
```

FastAPI should not assume every request is trustworthy merely because the service is intended for internal use.

Possible controls include:

| Mechanism | Purpose |
|---|---|
| Service credentials | Authenticate calling service |
| OAuth Client Credentials | Obtain machine-to-machine tokens |
| mTLS | Authenticate communicating systems using certificates |
| Private network controls | Restrict network accessibility |
| Signed identity claims | Convey verified user or tenant context |
| Permission checks | Authorize requested operations |

Do not blindly trust organization IDs or user IDs supplied in ordinary request headers without verifying their provenance.

---

## 27.75 Synchronous vs asynchronous microservice communication

| Synchronous communication | Asynchronous communication |
|---|---|
| Caller waits for response | Caller submits work or publishes event |
| Commonly HTTP or RPC | Commonly queues or event streams |
| Suitable for immediate queries | Suitable for long-running jobs |
| Direct dependency on service availability | Better execution decoupling |

### Practical example

For fetching contract details:

```text
Django → FastAPI → Immediate Response
```

For processing one million documents:

```text
Django
   ↓
Submit Job
   ↓
SQS / Redis Streams
   ↓
Workers Process Independently
   ↓
Persist Results
   ↓
Notify Client
```

A production AI platform will often use both approaches.

---

# Part O: API Security

## 27.76 Common API security vulnerabilities

| Vulnerability | Example | Prevention |
|---|---|---|
| Broken object-level authorization | User retrieves another organization's document | Object-level permission checks |
| Broken authentication | Invalid or expired tokens accepted | Proper token verification |
| SQL injection | User input changes SQL structure | Parameterized queries |
| Excessive data exposure | API returns password hashes or internal metadata | Explicit response schemas |
| Unrestricted resource consumption | User submits thousands of expensive requests | Quotas and rate limits |
| SSRF | Backend fetches arbitrary internal URLs | Validate permitted destinations |
| Improper inventory management | Old insecure APIs remain accessible | Version and endpoint management |
| Unsafe external API consumption | Blindly trust third-party responses | Validate upstream data |

---

## 27.77 What is BOLA?

BOLA stands for **Broken Object Level Authorization**.

Suppose a user is authorized to retrieve:

```http
GET /api/documents/101
```

They change the request to:

```http
GET /api/documents/102
```

If document 102 belongs to another organization and the backend returns it without checking permissions, the application has an object-level authorization vulnerability.

### Incorrect approach

```python
document = Document.objects.get(
    id=document_id
)
```

### Better starting point

```python
document = Document.objects.filter(

    id=document_id,

    organization_id=(
        request.user.organization_id
    )

).first()
```

Additional private-space, matter, team and document-level policies may still be required.

This is particularly relevant to multi-tenant legal applications containing confidential documents.

---

## 27.78 What is SQL injection?

SQL injection occurs when untrusted input is interpreted as part of a SQL command.

### Incorrect approach

```python
query = (
    f"SELECT * FROM users "
    f"WHERE email = '{email}'"
)
```

### Correct approach

```python
cursor.execute(

    "SELECT * FROM users WHERE email = %s",

    (email,)
)
```

Parameters are passed separately from the SQL statement.

This is essential when implementing AI-powered database querying and Text-to-SQL functionality.

---

## 27.79 What is SSRF?

SSRF stands for **Server-Side Request Forgery**.

It can occur when an application accepts an external URL and fetches it without adequate security checks.

For example, your document-import service might accept:

```json
{
  "document_url": "https://example.com/file.pdf"
}
```

The backend should restrict which destinations can be fetched.

Appropriate controls include URL allowlists, scheme restrictions, network egress controls, redirect validation and protection against access to private infrastructure.

This is important for web scraping services, document imports and AI agents with network tools.

---

# Part P: API Documentation and Testing

## 27.80 What is OpenAPI?

OpenAPI is a specification for describing HTTP APIs.

It defines endpoints, parameters, authentication requirements, request bodies and response schemas in a machine-readable representation.

Example:

```yaml
paths:
  /documents/{document_id}:
    get:
      summary: Retrieve document
      parameters:
        - name: document_id
          in: path
          required: true
          schema:
            type: integer
```

---

## 27.81 OpenAPI vs Swagger

| OpenAPI | Swagger |
|---|---|
| API description specification | Ecosystem of API tooling |
| Machine-readable API contract | Includes interactive documentation tools |
| Defines operations and schemas | Helps visualize and interact with APIs |

FastAPI automatically generates OpenAPI descriptions from supported route declarations and models, and provides interactive documentation. [FastAPI](https://fastapi.tiangolo.com/?utm_source=chatgpt.com)

---

## 27.82 API testing using Postman

Postman is useful for manually developing and testing APIs.

You can configure:

- HTTP methods and endpoints.
- Authentication headers.
- JSON request bodies.
- Environment variables.
- Response assertions.
- API collections.

For example, your Interact API can be tested with different combinations of `answer_style`, `overall_mode`, `follow_up` and batch-processing options.

---

## 27.83 Automated API testing using Pytest

FastAPI provides a testing interface suitable for ordinary endpoint tests. [FastAPI](https://fastapi.tiangolo.com/tutorial/testing/?utm_source=chatgpt.com)

```python
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "API is running"
    }
```

### Test input validation

```python
def test_invalid_analysis_request():

    response = client.post(

        "/analyze",

        json={
            "document_ids": [],
            "question": "",
            "answer_style": "invalid",
            "overall_mode": "each"
        }
    )

    assert response.status_code == 422
```

The test assumes the previously defined endpoint and request model.

---

## 27.84 Types of API tests

| Test | Purpose |
|---|---|
| Unit test | Test individual functions |
| Integration test | Verify interactions with databases or services |
| Contract test | Verify producer-consumer compatibility |
| Authentication test | Verify identity controls |
| Authorization test | Verify object and role permissions |
| Load test | Verify performance under demand |
| Security test | Identify vulnerabilities |
| Regression test | Prevent previously fixed issues |
| End-to-end test | Verify complete user workflow |

For AI integrations, mock external LLM calls in ordinary unit tests and separately maintain controlled integration and evaluation tests.

---

# Part Q: Practical Project — AI-Powered Business Analytics API

This project is particularly relevant to your target role and could complement OfflineLM as your second interview project.

## 27.85 Problem statement

Develop a backend application that allows management to:

- Retrieve business KPIs.
- Compare monthly performance.
- Analyze regional sales.
- Identify underperforming areas.
- Ask natural-language business questions.
- Generate AI-powered MIS reports.
- Monitor report-generation progress.

### Technology stack

| Component | Technology |
|---|---|
| Backend | FastAPI |
| Database | PostgreSQL |
| Data analysis | Pandas and NumPy |
| Validation | Pydantic |
| AI analysis | LLM provider |
| Background jobs | Celery or durable workers |
| Event delivery | Redis Streams and SSE |
| Dashboard | Streamlit or Next.js |
| Testing | Pytest |

---

## 27.86 Design the endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Application health |
| GET | `/api/kpis` | Overall business metrics |
| GET | `/api/kpis/monthly` | Monthly performance |
| GET | `/api/kpis/regional` | Regional performance |
| POST | `/api/analysis` | Natural-language AI analysis |
| POST | `/api/reports` | Create report-generation job |
| GET | `/api/reports/{id}` | Retrieve report status |
| GET | `/api/reports/{id}/events` | Stream report progress |
| GET | `/api/reports/{id}/download` | Retrieve completed report |
| POST | `/api/reports/{id}/cancel` | Request cancellation |

---

## 27.87 Step 1: Create an example dataset

All monetary values are in rupees.

```python
import pandas as pd

df = pd.DataFrame({

    "month": [

        "2026-10", "2026-10", "2026-10",

        "2026-11", "2026-11", "2026-11"
    ],

    "region": [

        "West", "South", "North",

        "West", "South", "North"
    ],

    "revenue": [

        2500000, 1500000, 1000000,

        1400000, 1200000, 900000
    ],

    "expenses": [

        1500000, 900000, 600000,

        1600000, 900000, 600000
    ]
})
```

Calculate profit:

```python
df["profit"] = (
    df["revenue"] - df["expenses"]
)
```

---

## 27.88 Step 2: Create a KPI response model

```python
from pydantic import BaseModel


class KPIResponse(BaseModel):

    month: str

    revenue: int

    expenses: int

    profit: int

    profit_margin: float | None
```

---

## 27.89 Step 3: Implement the analytical service

```python
def calculate_kpis(month):

    selected = df[
        df["month"] == month
    ]

    if selected.empty:

        raise ValueError(
            "No data available for this month"
        )

    revenue = int(
        selected["revenue"].sum()
    )

    expenses = int(
        selected["expenses"].sum()
    )

    profit = revenue - expenses

    margin = (

        round(
            profit / revenue * 100,
            2
        )

        if revenue != 0

        else None
    )

    return {

        "month": month,

        "revenue": revenue,

        "expenses": expenses,

        "profit": profit,

        "profit_margin": margin
    }
```

The calculations are deterministic and do not depend on an LLM.

---

## 27.90 Step 4: Create the KPI endpoint

```python
from fastapi import (
    FastAPI,
    HTTPException,
    Query
)

app = FastAPI()


@app.get(
    "/api/kpis",
    response_model=KPIResponse
)
def get_kpis(

    month: str = Query(
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    )
):

    try:

        return calculate_kpis(month)

    except ValueError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc)
        )
```

Request:

```http
GET /api/kpis?month=2026-11
```

Expected response:

```json
{
  "month": "2026-11",
  "revenue": 3500000,
  "expenses": 3100000,
  "profit": 400000,
  "profit_margin": 11.43
}
```

---

## 27.91 Step 5: Create the regional performance endpoint

```python
@app.get("/api/kpis/regional")
def regional_kpis(month: str):

    selected = df[
        df["month"] == month
    ]

    if selected.empty:

        raise HTTPException(
            status_code=404,
            detail="No regional data available"
        )

    result = selected.groupby(

        "region",

        as_index=False

    ).agg(

        revenue=("revenue", "sum"),

        expenses=("expenses", "sum"),

        profit=("profit", "sum")
    )

    return result.to_dict(
        orient="records"
    )
```

Expected November results:

| Region | Revenue | Expenses | Profit |
|---|---:|---:|---:|
| North | ₹9 lakh | ₹6 lakh | ₹3 lakh |
| South | ₹12 lakh | ₹9 lakh | ₹3 lakh |
| West | ₹14 lakh | ₹16 lakh | -₹2 lakh |

---

## 27.92 Step 6: Create the AI analysis endpoint

```python
class AnalysisQuestion(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )

    month: str
```

```python
@app.post("/api/analysis")
async def analyze_business(

    request: AnalysisQuestion
):

    try:

        metrics = calculate_kpis(
            request.month
        )

    except ValueError:

        raise HTTPException(
            status_code=404,
            detail="Requested data unavailable"
        )

    prompt = f"""

    You are a business performance analyst.

    Answer the user's question using only
    the verified metrics supplied below.

    Do not invent numerical information.

    Distinguish observations from hypotheses.

    Metrics:
    {metrics}

    Question:
    {request.question}

    """

    return await generate_llm_answer(prompt)
```

`generate_llm_answer()` represents your actual asynchronous provider integration.

For production, the application should retrieve additional authorized metrics when necessary and validate the generated claims before presenting them as verified business facts.

---

## 27.93 Step 7: Generate a background report job

```python
from uuid import uuid4


@app.post(
    "/api/reports",
    status_code=202
)
async def create_report():

    report_id = str(uuid4())

    # Persist report job in database.

    # Submit work through durable queue.

    return {

        "report_id": report_id,

        "status": "queued",

        "status_url": (
            f"/api/reports/{report_id}"
        )
    }
```

The database and queue operations are intentionally shown as placeholders.

A complete implementation should create the persistent job and reliably publish its processing event, using an outbox or another appropriate coordination mechanism.

---

## 27.94 Complete architecture

```text
             BUSINESS DATA SOURCES
              CSV / Excel / APIs
                       ↓
                  ETL Pipeline
                       ↓
                   PostgreSQL
                       ↓
                 FastAPI Backend
                       │
       ┌───────────────┼────────────────┐
       ↓               ↓                ↓
   KPI APIs      AI Analysis API    Report API
       ↓               ↓                ↓
  Pandas / SQL      LLM Service     Durable Queue
       ↓               ↓                ↓
       │          AI Insights      Report Workers
       │               │                ↓
       │               │           Redis Streams
       │               │                ↓
       └───────────────┼────────────────┘
                       ↓
             Interactive Dashboard
```

The important design decision is that numerical computation, AI interpretation and asynchronous report generation are separate responsibilities.

---

# Part R: Important Interview Questions and Answers

| Interview question | Interview-ready answer |
|---|---|
| **1. What is an API?** | A defined interface through which software components communicate. |
| **2. What is REST?** | A resource-oriented architectural style for distributed systems. |
| **3. What is REST statelessness?** | Each request contains the information necessary to process it without relying on stored conversational request context. |
| **4. PUT vs PATCH?** | PUT generally replaces a resource representation; PATCH applies partial changes. |
| **5. What is idempotency?** | Repeating an operation produces the same intended effect. |
| **6. REST vs GraphQL?** | REST exposes resource-oriented interfaces; GraphQL allows clients to specify desired fields through queries. |
| **7. What is gRPC?** | A remote procedure call framework commonly using Protocol Buffers and HTTP/2. |
| **8. What is SOAP?** | An XML-based structured messaging protocol. |
| **9. Authentication vs authorization?** | Authentication verifies identity; authorization verifies permissions. |
| **10. What is JWT?** | A compact token format for transmitting claims. |
| **11. Is JWT encrypted?** | Ordinary signed JWTs are not necessarily encrypted. |
| **12. What is OAuth 2.0?** | A delegated authorization framework. |
| **13. What is OIDC?** | An identity layer built on OAuth 2.0. |
| **14. What is PKCE?** | A mechanism protecting authorization-code exchanges. |
| **15. What is RBAC?** | Role-Based Access Control. |
| **16. What is ABAC?** | Attribute-Based Access Control. |
| **17. Why use FastAPI?** | For type-based validation, dependency injection and asynchronous API development. |
| **18. What is Pydantic?** | A Python library for structured data validation and serialization. |
| **19. What is a DRF serializer?** | A component for validating and converting application data into API representations. |
| **20. What is dependency injection?** | Providing required dependencies to components instead of constructing them internally. |
| **21. What is middleware?** | Shared processing logic applied around requests and responses. |
| **22. What is ASGI?** | An asynchronous-capable Python application-server interface. |
| **23. What is WSGI?** | A traditional Python web-server/application interface. |
| **24. What is CORS?** | A mechanism governing permitted browser cross-origin access. |
| **25. What is a preflight request?** | An OPTIONS request used by browsers to check applicable cross-origin permissions. |
| **26. What is polling?** | Repeatedly requesting status information. |
| **27. What is a webhook?** | An event-driven HTTP notification sent to another application. |
| **28. What is SSE?** | Server-to-client event streaming over HTTP. |
| **29. What is WebSocket?** | A persistent bidirectional communication protocol. |
| **30. SSE vs WebSocket?** | SSE is server-to-client event delivery; WebSockets support bidirectional communication. |
| **31. Can SSE responses use POST?** | Yes, but native browser EventSource does not support supplying a POST request body. |
| **32. What is API pagination?** | Returning large result sets in manageable sections. |
| **33. What is API versioning?** | Managing changes to API contracts across versions. |
| **34. What is an idempotency key?** | An identifier allowing a supported server to recognize repeated logical requests. |
| **35. What is HTTP 202?** | The request was accepted for processing, but processing is not necessarily complete. |
| **36. HTTP 401 vs 403?** | 401 indicates authentication is needed or invalid; 403 indicates the request is refused. |
| **37. What is HTTP 429?** | Too Many Requests. |
| **38. What is a circuit breaker?** | A mechanism that temporarily limits calls to an unhealthy dependency. |
| **39. What is the bulkhead pattern?** | Isolating resources to prevent failures from spreading across workloads. |
| **40. What is an API Gateway?** | A centralized entry point for routing and managing API access. |
| **41. What is OpenAPI?** | A specification for describing HTTP APIs. |
| **42. What is BOLA?** | Broken Object Level Authorization. |
| **43. What is SSRF?** | Server-Side Request Forgery involving unsafe server-initiated network requests. |
| **44. How do you secure webhook endpoints?** | Verify signatures, validate payloads, prevent replay and process events idempotently. |
| **45. How do you integrate unreliable third-party APIs?** | Use timeouts, bounded retries, rate limits, circuit breakers, validation and monitoring. |

---

# Part S: Scenario-Based Interview Questions

## Scenario 1: Your LLM API takes 60 seconds to respond

**Interviewer:** How would you improve the user experience?

**Suggested answer:**

I would use asynchronous provider calls to avoid blocking other application requests.

For interactive generation, I would stream incremental model responses through SSE or another suitable streaming mechanism.

For long-running batch workloads, I would return HTTP 202 with a session or job identifier and process the work using durable background workers.

The user could retrieve the execution status or subscribe to progress events.

---

## Scenario 2: Your third-party API becomes unavailable

I would classify the error, apply appropriate timeouts and use bounded retries for transient failures.

If the provider remains unhealthy, a circuit breaker would prevent repeated unnecessary calls.

Where an approved alternative exists, I could route requests to a fallback service while preserving quality and security requirements.

I would also monitor provider failure rates and communicate meaningful service status to the client.

---

## Scenario 3: Users click the Generate Report button multiple times

I would implement idempotency keys and persistent operation identifiers.

Repeated equivalent requests should return the existing report job rather than generating multiple reports.

I would additionally use database uniqueness constraints and atomic job creation to handle simultaneous requests.

---

## Scenario 4: A user refreshes the browser during LLM streaming

I would separate session execution from the frontend connection where continued execution is required.

The session state and generated events would be persisted appropriately.

After refresh, the frontend would restore the session identifier and request previously generated content or reconnect using the last received event identifier.

This is directly relevant to your Interact session-restoration functionality.

---

## Scenario 5: One user can access another organization's private documents

I would treat this as an object-level authorization issue.

Authentication alone does not establish permission to retrieve a particular document.

I would enforce organization, team, private-space and document-level access restrictions in the backend and add automated cross-tenant authorization tests.

---

## Scenario 6: You need to integrate Google Drive into a contract management application

I would use the provider's supported OAuth authorization flow rather than requesting user passwords.

I would request only the necessary scopes, securely manage access and refresh tokens, validate authorization responses and respect provider rate limits.

The integration would be isolated behind a dedicated service client.

---

## Scenario 7: A payment webhook is delivered twice

I would verify the provider's webhook signature and use a stable provider event identifier for idempotent processing.

The event receipt and subscription or quota update should be committed atomically where possible.

Duplicate delivery should not result in duplicate payments, subscriptions or token allocations.

---

## Scenario 8: Your API returns millions of records and becomes slow

I would introduce server-side filtering, pagination and database indexes appropriate for common query patterns.

Instead of loading the entire dataset into memory, I would retrieve bounded result sets.

For large exports, I would consider asynchronous generation and controlled file streaming.

---

## Scenario 9: How would you build an API around an AI agent?

I would expose a validated request interface containing the user's objective and permitted context.

The backend would authenticate the user, authorize available tools and create an execution session.

The agent would operate under bounded iterations, timeouts and resource limits.

Its tool calls and outputs would be validated, and progress could be delivered through SSE.

Consequential external actions would require appropriate authorization and approval.

---

## Scenario 10: Why are Django and FastAPI both used in your application?

> Django provides a strong foundation for business application development, including user management, database models, organization permissions and administrative functionality.
>
> FastAPI is particularly useful for asynchronous AI microservices involving concurrent model requests, document retrieval, streaming responses and external provider integration.
>
> Separating these responsibilities allows the application backend and computational AI workloads to evolve and scale independently.

---

# Part T: How to Explain Your Professional Experience

Your existing projects give you relevant examples for almost every major concept in this lesson.

| Your existing project or feature | API engineering concept |
|---|---|
| Django application backend | REST API development |
| FastAPI microservice | Async AI service |
| Anthropic Claude integration | Third-party API integration |
| AWS Bedrock Knowledge Base | External retrieval API |
| `AsyncAnthropic` | Asynchronous provider communication |
| `StreamingResponse` | HTTP streaming |
| Redis Streams | Event-driven architecture |
| Django Channels | WebSocket communication |
| Batch-status SSE | Real-time progress updates |
| `/interact` | AI analysis endpoint |
| `/interact/document-search/` | Retrieval endpoint |
| Interact session polling | Asynchronous job status |
| Session cancellation API | Execution lifecycle management |
| ContextLog | Persistent conversation context |
| Session restoration | Reconnection and state management |
| Pydantic models | Request and response validation |
| PostgreSQL | Persistent application state |
| S3 presigned URLs | Controlled object access |
| Stripe and PayU integrations | External payment APIs |
| Organization and team permissions | RBAC and object authorization |
| Case-tracking integration | Service-to-service communication |
| LLM usage monitoring | API observability |

## Interview-ready professional introduction

> In my current role, I have worked extensively with Python-based API development using Django and FastAPI for AI-powered legal technology applications.
>
> My experience includes integrating Anthropic Claude and AWS Bedrock, building document analysis and retrieval APIs, implementing asynchronous streaming responses, and managing long-running batch-processing workflows.
>
> I have worked with Redis Streams, SSE, WebSockets and PostgreSQL to support real-time communication, session management and processing-state persistence.
>
> I understand the importance of secure API design, request validation, authentication, authorization, error handling and controlled concurrency.
>
> For third-party integrations, I consider timeouts, retries, rate limits, idempotency and monitoring to ensure reliable communication between services.

When discussing your experience, distinguish mechanisms you have actually implemented from architectural improvements you are proposing.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| API | Communication interface |
| REST | Resource-oriented architecture |
| CRUD | Create, Read, Update, Delete |
| GET | Retrieve |
| POST | Submit |
| PUT | Replace |
| PATCH | Partially modify |
| DELETE | Remove |
| Statelessness | Self-contained requests |
| Idempotency | Same intended effect when repeated |
| SOAP | XML messaging |
| GraphQL | Client-selected fields |
| gRPC | Remote procedure calls |
| Authentication | Verify identity |
| Authorization | Verify permissions |
| JWT | Token format |
| OAuth | Delegated authorization |
| OIDC | Identity layer |
| PKCE | Protect authorization-code exchange |
| RBAC | Role-based permissions |
| ABAC | Attribute-based permissions |
| FastAPI | Type-based Python API framework |
| DRF | Django API toolkit |
| Pydantic | Data validation |
| Dependency injection | Supply required dependencies |
| Middleware | Shared request processing |
| ASGI | Async-capable server interface |
| WSGI | Traditional server interface |
| CORS | Browser cross-origin policy |
| Polling | Repeated status checks |
| Webhook | Event notification |
| SSE | Server-to-client events |
| WebSocket | Bidirectional connection |
| Pagination | Bounded result sets |
| Circuit breaker | Stop repeated dependency failures |
| Bulkhead | Isolate workload resources |
| API Gateway | Centralized API access |
| OpenAPI | API description specification |
| Swagger | API documentation tooling |
| BOLA | Missing object-level authorization |
| SSRF | Unsafe server-side network access |

---

# What Should You Prioritize for This Interview?

| Concept | Priority |
|---|---|
| REST API fundamentals | Very High |
| HTTP methods and status codes | Very High |
| Authentication vs authorization | Very High |
| JWT authentication | Very High |
| OAuth 2.0 and OIDC | Very High |
| FastAPI | Very High |
| Django REST Framework | Very High |
| Pydantic validation | Very High |
| Async API integration | Very High |
| Middleware and dependency injection | Very High |
| Third-party API error handling | Very High |
| Webhooks vs polling | Very High |
| SSE vs WebSockets | Very High |
| LLM response streaming | Very High |
| API idempotency | Very High |
| API security and tenant isolation | Very High |
| Background job APIs | Very High |
| API testing | Very High |
| CORS | High |
| Circuit breakers | High |
| API versioning | High |
| Pagination | High |
| API Gateway | High |
| GraphQL | Medium to High |
| gRPC | Medium to High |
| SOAP | Medium |

The code examples are educational and have not been independently executed here. The external endpoints, business datasets and infrastructure configurations are illustrative. Production implementations require actual provider configuration, persistence, authentication and security controls.

---

# The Most Important Takeaway

Remember this complete API engineering architecture:

```text
FASTAPI / DJANGO
    → Expose application capabilities

PYDANTIC / SERIALIZERS
    → Validate requests and responses

JWT / OAUTH
    → Establish identity and delegated access

RBAC / ABAC
    → Enforce permissions

HTTPX / SDKs
    → Integrate external services

ASYNCIO
    → Handle concurrent I/O

REDIS / SQS
    → Coordinate long-running workloads

SSE
    → Stream AI-generated responses

WEBSOCKETS
    → Enable bidirectional communication

WEBHOOKS
    → Receive external events

POSTGRESQL
    → Persist application state

RETRIES / CIRCUIT BREAKERS
    → Handle dependency failures

PYTEST
    → Verify application correctness
```

**A strong AI Engineer should be able to build secure, reliable and scalable APIs around AI capabilities, rather than merely writing a function that calls an LLM.**

---

# Preparation Progress: 27/48 Topics (56.25%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 10/17 | 58.82% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **27/48** | **56.25%** |

`███████████░░░░░░░░░` **56.25%**

---

# Next: Topic 28 — SQL, PostgreSQL and Database Management

This is another **very high-priority topic** for your target AI Engineer role.

| Upcoming concept | What you will learn |
|---|---|
| DBMS vs RDBMS | Database fundamentals |
| SQL vs NoSQL | Database selection |
| PostgreSQL | Relational database architecture |
| DDL, DML, DQL, DCL, TCL | SQL command categories |
| Primary and foreign keys | Data relationships |
| Database normalization | 1NF, 2NF, 3NF and BCNF |
| SQL joins | Combining multiple tables |
| Subqueries | Nested SQL operations |
| CTEs | Common Table Expressions |
| Window functions | Advanced analytical calculations |
| GROUP BY and HAVING | Business KPI aggregation |
| Indexes | B-tree, GIN, GiST, BRIN and composite indexes |
| EXPLAIN ANALYZE | Query performance analysis |
| ACID | Transaction guarantees |
| Isolation levels | Concurrent transaction behavior |
| MVCC | PostgreSQL concurrency |
| Database locks | Safe concurrent updates |
| Deadlocks | Transaction conflicts |
| Views and materialized views | Analytical data access |
| Triggers | Database-driven automation |
| Stored procedures | Database-side execution |
| Connection pooling | Efficient database connections |
| Django ORM | Database interaction |
| SQLAlchemy | Python ORM and SQL toolkit |
| Async database operations | Non-blocking database access |
| pgvector | Vector similarity search |
| Text-to-SQL | AI-powered database querying |
| SQL interview coding | Practical query exercises |
| Business analytics | MIS and dashboard SQL queries |

SQL will be particularly important when we move into **business analytics, dashboard development, automated MIS reporting and AI-powered natural-language data analysis**.

Say **Next** to continue with Topic 28.