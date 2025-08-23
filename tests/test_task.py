from uuid import uuid4

import pytest


@pytest.mark.asyncio
class TestTasks:

    async def test_create_task(self, client):
        response = await client.post(
            "/tasks/create", json={"title": "Test Task", "description": "Testing..."}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Test Task"
        assert "id" in data
        self.task_id = data["id"]

    async def test_get_task(self, client):
        response = await client.post("/tasks/create", json={"title": "GetTask"})
        task_id = response.json()["id"]

        response = await client.get(f"/tasks/get/{task_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "GetTask"

    async def test_update_task(self, client):
        response = await client.post("/tasks/create", json={"title": "UpdateMe"})
        task_id = response.json()["id"]

        response = await client.put(
            f"/tasks/update/{task_id}", json={"title": "Updated"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated"

    async def test_delete_task(self, client):
        response = await client.post("/tasks/create", json={"title": "DeleteMe"})
        task_id = response.json()["id"]

        response = await client.delete(f"/tasks/delete/{task_id}")
        assert response.status_code == 204

        response = await client.get(f"/tasks/get/{task_id}")
        assert response.status_code == 404

    async def test_list_tasks(self, client):
        await client.post("/tasks/create", json={"title": "List1"})
        await client.post("/tasks/create", json={"title": "List2"})

        response = await client.get("/tasks/get/list")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 2

    async def test_get_nonexistent_task(self, client):
        fake_id = str(uuid4())
        response = await client.get(f"/tasks/get/{fake_id}")
        assert response.status_code == 404

    async def test_update_nonexistent_task(self, client):
        fake_id = str(uuid4())
        response = await client.put(
            f"/tasks/update/{fake_id}", json={"title": "Nothing"}
        )
        assert response.status_code == 404

    async def test_delete_nonexistent_task(self, client):
        fake_id = str(uuid4())
        response = await client.delete(f"/tasks/delete/{fake_id}")
        assert response.status_code == 404

    async def test_create_task_empty_title(self, client):
        response = await client.post("/tasks/create", json={"title": ""})
        assert response.status_code == 422

    async def test_get_task_invalid_uuid(self, client):
        response = await client.get("/tasks/get/invalid-uuid")
        assert response.status_code == 422

    async def test_update_task_invalid_uuid(self, client):
        response = await client.put("/tasks/update/invalid-uuid", json={"title": "X"})
        assert response.status_code == 422

    async def test_delete_task_invalid_uuid(self, client):
        response = await client.delete("/tasks/delete/invalid-uuid")
        assert response.status_code == 422
