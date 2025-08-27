Перепрошую за помилку. Ви абсолютно праві, я помилково використав текст із попереднього обговорення.

Ось MD-файл, створений зі статті за вашим посиланням, з видаленням усіх зайвих елементів.

-----

# Beyond Async/Await: 10 Advanced JS/TS Techniques Senior Engineers Use

## Introduction

JavaScript and TypeScript are constantly evolving. While `async/await` revolutionized asynchronous programming, the landscape of advanced techniques continues to expand. Senior engineers leverage a powerful toolkit of patterns and features to write cleaner, more efficient, and scalable code.

This article dives into 10 advanced techniques that go beyond the basics.

## 1\. Top-Level Await

Top-level await allows you to use the `await` keyword outside of an `async` function, at the top level of a module.

**Use Case:**

  - **Module Initialization:** Conditionally loading modules or fetching initial configuration data before the rest of the application runs.
  - **Resource Loading:** Initializing database connections or loading critical resources dynamically.

**Example:**

```javascript
// config.ts
const configResponse = await fetch('/api/config');
export const config = await configResponse.json();

// db.ts
import { Client } from 'pg';
const client = new Client();
await client.connect();
export default client;
```

This simplifies initialization code that would otherwise require an immediately-invoked async function `(async () => { ... })();`.

## 2\. The `using` Declaration and `Symbol.asyncDispose`

Introduced in ECMAScript 2023, the `using` declaration provides a clean way to manage resources that require explicit disposal. It automatically calls a disposal method when the block scope is exited.

**Use Case:**

  - Automatically closing database connections, file handles, or network sockets.
  - Cleaning up temporary resources like event listeners or timers.

**Example:**

```typescript
import { createConnection } from 'some-db-library';

function doWork() {
  using dbConnection = createConnection(); // `dbConnection` will be auto-disposed
  dbConnection.query('SELECT * FROM users');
  // No need for a finally block to close the connection
}
```

For asynchronous cleanup, you can use `await using` with `Symbol.asyncDispose`.

```typescript
class DatabaseConnection {
  async connect() { /* ... */ }
  async close() { /* ... */ }

  async [Symbol.asyncDispose]() {
    await this.close();
  }
}

async function performQuery() {
  const conn = new DatabaseConnection();
  await conn.connect();

  await using db = conn; // Asynchronously closes when scope exits
  // ... perform database operations
}
```

## 3\. Promise Combinators: `all`, `allSettled`, `any`, `race`

While not new, senior engineers have a deep understanding of when to use each promise combinator.

  - **`Promise.all(promises)`:** Fulfills when *all* promises fulfill, or rejects as soon as *one* promise rejects. Use it when all tasks must succeed.
  - **`Promise.allSettled(promises)`:** Fulfills when *all* promises have settled (either fulfilled or rejected). Use it when you need to know the outcome of every promise, regardless of success.
  - **`Promise.any(promises)`:** Fulfills as soon as *one* promise fulfills, or rejects if *all* promises reject. Use it when you only need one successful outcome from multiple sources.
  - **`Promise.race(promises)`:** Settles as soon as *one* promise settles (fulfills or rejects). Use it for scenarios like implementing a timeout.

**Example: Implementing a Timeout with `race`**

```javascript
function fetchWithTimeout(url, timeout = 5000) {
  const fetchPromise = fetch(url);
  const timeoutPromise = new Promise((_, reject) =>
    setTimeout(() => reject(new Error('Request timed out')), timeout)
  );

  return Promise.race([fetchPromise, timeoutPromise]);
}
```

## 4\. Generators and `yield`

Generators (`function*`) can be paused and resumed, producing a sequence of values via the `yield` keyword. While `async/await` is syntactic sugar over generators, they are still powerful on their own.

**Use Case:**

  - **Lazy Evaluation:** Generating a large sequence of values on demand without holding them all in memory.
  - **Stateful Iterators:** Creating complex, stateful iterators that are cleaner than class-based implementations.

**Example: Infinite Sequence**

```javascript
function* infiniteIdGenerator() {
  let id = 1;
  while (true) {
    yield id++;
  }
}

const getId = infiniteIdGenerator();
console.log(getId.next().value); // 1
console.log(getId.next().value); // 2
```

## 5\. The Pipeline Operator (`|>`)

The pipeline operator (currently Stage 2 in TC39) provides a more readable way to chain function calls.

**Use Case:**

  - Improving readability of data transformation sequences.

**Example:**

```javascript
// Without pipeline
const result = uppercase(exclaim(doubled(5))); // "10!"

// With pipeline
const result = 5
  |> doubled
  |> exclaim
  |> uppercase; // "10!"
```

## 6\. Pattern Matching (with `switch (true)`)

While JavaScript doesn't have native pattern matching like some languages, a `switch (true)` block can be used to simulate it for complex conditional logic.

**Use Case:**

  - Handling complex state transitions or different data structures in a readable way.

**Example:**

```typescript
function handleResponse(response: { status: number; data?: any; error?: string }) {
  switch (true) {
    case response.status === 200:
      console.log('Success:', response.data);
      break;
    case response.status >= 400 && response.status < 500:
      console.error('Client Error:', response.error);
      break;
    case response.status >= 500:
      console.error('Server Error:', response.error);
      break;
    default:
      console.log('Unhandled status:', response.status);
  }
}
```

## 7\. `AbortController`

`AbortController` provides a standard way to signal abortion to asynchronous tasks, most notably `fetch` requests.

**Use Case:**

  - Canceling a fetch request when a user navigates away from a component or triggers a new request.
  - Preventing memory leaks in components that perform async operations.

**Example (React):**

```typescript
import { useEffect, useState } from 'react';

function UserProfile({ userId }) {
  const [user, setUser] = useState(null);

  useEffect(() => {
    const controller = new AbortController();
    const signal = controller.signal;

    fetch(`/api/users/${userId}`, { signal })
      .then(res => res.json())
      .then(setUser)
      .catch(err => {
        if (err.name === 'AbortError') {
          console.log('Fetch aborted');
        }
      });

    // Cleanup function to abort on unmount
    return () => {
      controller.abort();
    };
  }, [userId]);

  // ...
}
```

## 8\. TypeScript’s `satisfies` Operator

The `satisfies` operator (TS 4.9+) allows you to validate that an expression matches a certain type without changing the resulting type of that expression.

**Use Case:**

  - Ensuring an object conforms to a type while preserving its specific, inferred type for better autocompletion.

**Example:**

```typescript
type Route = { path: string; component: () => JSX.Element };

// `routes` is still inferred as `{ home: { ... }, about: { ... } }`
// which allows `Object.keys(routes)` to be `'home' | 'about'`
const routes = {
  home: { path: '/', component: HomeComponent },
  about: { path: '/about', component: AboutComponent },
} satisfies Record<string, Route>;

// Without `satisfies`, `routes` would be typed as `Record<string, Route>`
// and `Object.keys(routes)` would be `string[]`.
```

## 9\. Type Predicates

Type predicates are functions that return a boolean and have a special return type signature (`parameter is Type`) that signals to the TypeScript compiler that a variable is of a specific type within a certain scope.

**Use Case:**

  - Filtering arrays of mixed types and ending up with a correctly typed array.

**Example:**

```typescript
interface Car { drive(): void; }
interface Bike { ride(): void; }

type Vehicle = Car | Bike;

function isCar(vehicle: Vehicle): vehicle is Car {
  return 'drive' in vehicle;
}

const fleet: Vehicle[] = [/* ... */];
const cars: Car[] = fleet.filter(isCar); // `cars` is correctly typed as Car[]
```

## 10\. `Promise.withResolvers()`

A new feature that provides a more ergonomic way to create a promise that can be resolved or rejected from outside its constructor.

**Use Case:**

  - Managing promises in event-driven architectures or when the resolving action is separate from the promise creation.

**Example:**

```javascript
function createEventPromise() {
  const { promise, resolve, reject } = Promise.withResolvers();

  // Store the resolve/reject functions somewhere to be called later
  eventEmitter.once('done', (data) => resolve(data));
  eventEmitter.once('error', (err) => reject(err));

  return promise;
}

const data = await createEventPromise();
```

This avoids the boilerplate of the `new Promise((resolve, reject) => { ... })` constructor when `resolve` and `reject` need to be accessed from an outer scope.