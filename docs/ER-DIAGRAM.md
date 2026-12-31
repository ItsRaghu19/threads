# ER Diagram – Threads

## Entities

1. **User:** Stores user authentication information.
2. **Profile:** Stores additional user information, including bio and profile picture.
3. **Post:** Stores user posts with text content and an optional image.
4. **Like:** Stores likes given by users to posts.
5. **Follow:** Stores following relationships between users.
6. **Comment:** Stores comments and nested replies.

## Entity Relationships

- Each user has one profile.
- One user can create multiple posts.
- One user can like multiple posts.
- One post can receive multiple likes.
- One user can follow multiple users.
- One user can have multiple followers.
- One user can create multiple comments.
- One post can contain multiple comments.
- One comment can have multiple replies through a self-referencing relationship.

## Constraints

- Each profile belongs to exactly one user.
- A user can like a particular post only once.
- A user can follow another user only once.
- A user cannot follow themselves.
- A comment can have an optional parent comment to support nested replies.
- Post images and profile pictures are optional.
- Only the owner can update or delete their own posts and comments.

## Mermaid ER Diagram

```mermaid
erDiagram
    USER ||--|| PROFILE : has
    USER ||--o{ POST : creates
    USER ||--o{ LIKE : gives
    POST ||--o{ LIKE : receives
    USER ||--o{ FOLLOW : follower
    USER ||--o{ FOLLOW : following
    POST ||--o{ COMMENT : contains
    USER ||--o{ COMMENT : writes
    COMMENT o|--o{ COMMENT : replies

    USER {
        int id PK
        string username
        string email
        string password
    }

    PROFILE {
        int id PK
        int user_id FK
        string bio
        string profile_picture
    }

    POST {
        int id PK
        int user_id FK
        text content
        string image
        datetime created_at
        datetime updated_at
    }

    LIKE {
        int id PK
        int user_id FK
        int post_id FK
        datetime created_at
    }

    FOLLOW {
        int id PK
        int follower_id FK
        int following_id FK
        datetime created_at
    }

    COMMENT {
        int id PK
        int user_id FK
        int post_id FK
        int parent_id FK
        text content
        datetime created_at
        datetime updated_at
    }
```
