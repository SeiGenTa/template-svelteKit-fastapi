import { env } from "$env/dynamic/private";
import type { ServerLoad } from "@sveltejs/kit";

interface userData {
    id: number,
    username: string,
    email: string,
}

/**
 * 
 * @param param0 
 * @returns 
 */
export const load: ServerLoad = async ({ depends, cookies }) => {
    const backendUrl = env.URL_BACKEND ?? "http://back-dev:5000";
    depends("app:auth");
    const jwt = cookies.get("jwt");
    const reset_jwt = cookies.get("reset_jwt");
    if (!jwt && !reset_jwt) {
        return {}
    }
    if (jwt) {
        const response = await fetch(`${backendUrl}/auth`, {
            method: "GET",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${jwt}`
            },
        });
        if (!response.ok) {
            cookies.delete("jwt", { path: "/" });
            cookies.delete("reset_jwt", { path: "/" });
            return {}
        }
        const result = await response.json();
        return {
            user: result as userData
        }
    }

    if (reset_jwt) {
        const response = await fetch(`${backendUrl}/auth/refresh`, {
            method: "GET",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ refresh_token: reset_jwt }),
        });
        if (!response.ok) {
            cookies.delete("jwt", { path: "/" });
            cookies.delete("reset_jwt", { path: "/" });
            return {}
        }
        const result = await response.json();
        //JWT is valid for 1 hour and JWT refresh token is valid for 24 hours, so we set the cookie to expire in 24 hours
        cookies.set("jwt", result.user_data.jwt, { path: "/", httpOnly: true, maxAge: 60 * 60 });
        cookies.set("reset_jwt", result.user_data.reset_jst, { path: "/", httpOnly: true, maxAge: 60 * 60 * 24 });
        return {
            user: {
                id: result.user_data.id,
                username: result.user_data.username,
                email: result.user_data.email ?? "",
            }
        }
    }
}