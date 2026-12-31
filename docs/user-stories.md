# User Stories – Threads

## Core Features

### Authentication

- As a visitor, I should be able to register an account so that I can use Threads. (Sign Up)
- As a registered user, I should be able to login to my account. (Authentication)
- As a logged-in user, I should be able to logout from my account. (Logout)

### User Profile

- As a user, I should be able to view other users' profiles.
- As a user, I should be able to update my own profile. (Profile Management)

### Posts (Threads)

- As a user, I should be able to see all posts.
- As a logged-in user, I should be able to create a post. (Create Post)
- As a user, I should be able to update my own post. (Update Post)
- As a user, I should be able to delete my own post. (Delete Post)

### Likes

- As a logged-in user, I should be able to like a post. (Like)
- As a user, I should be able to unlike a post. (Unlike)
- As a user, I should be able to see the number of likes on a post. (Like Count)

### Following / Connections

- As a logged-in user, I should be able to follow another user. (Follow)
- As a user, I should be able to unfollow another user. (Unfollow)
- As a user, I should be able to see my followers. (Followers)
- As a user, I should be able to see the people I follow. (Following)
- As a user, I should be able to see posts from people I follow. (Feed)

### Comments and Replies

- As a logged-in user, I should be able to comment on a post. (Create Comment)
- As a user, I should be able to reply to an existing comment. (Threaded Comments)
- As a user, I should be able to update my own comment. (Update Comment)
- As a user, I should be able to delete my own comment. (Delete Comment)
- As a user, I should be able to view replies to a comment. (View Replies)

### Error Handling and Authorization

- As a visitor, I should be able to see an appropriate error page if I enter an invalid URL. (404 Error)
- As a user, I should not be able to update or delete another user's post.
- As a user, I should not be able to update or delete another user's comment.
- As a visitor, I should be redirected to login when accessing protected features. (Authorization)

## Bonus Features

### Search

- As a user, I should be able to search for other users using their usernames. (User Search)

### Data Export

- As a logged-in user, I should be able to export my posts as a file. (Celery Background Task)
