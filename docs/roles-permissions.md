# Roles Are Labels, Not Credentials

**Version:** 1.0

## Principle

In this workflow, the roles **planner**, **worker**, and **reviewer** are **task labels** attached to agent tasks. They describe the kind of work being performed:

| Role | Task description |
| ------ | ------------------ |
| planner | Reads specs, proposes plans, identifies required updates |
| worker | Applies plans: edits files, writes code, updates docs |
| reviewer | Verifies changes against specs, reports gaps |

## What roles do NOT do

- They do not authenticate any user, agent, or service.
- They do not grant system permissions.
- They do not provide access to protected resources, APIs, secrets, or infrastructure.
- A task labeled "reviewer" does not confer review authority over production systems; it only describes the checking activity within this document-driven workflow.

## Permissions model

System permissions are governed separately by the host environment, the operating system, file ACLs, and any authentication service in use. Role labels in this workflow have no bearing on those permissions. Do not treat a planner/worker/reviewer label as a security principal.
